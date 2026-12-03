"""Model builders + Aydin energy-balance calibration for the RC shear-wall study.

Calibration follows Aydin (2017), OLM Sec. 2.2 (Eqs 2.1-2.3): equate the elastic energy a
continuum stores under an affine strain field to the energy the same-geometry lattice stores with
EA = 1, and solve for the one uniform EA. It needs NO reference model and NO FE solve — the
affine field makes every strut elongation exact, so the balance is a closed-form sum over the
strut list (`rclattice.calibration.energy_balance_area`, D47).

Two consequences shape how it is used here:

  * A_t = EA_t / E is INDEPENDENT of E. One calibrated area therefore serves all three concrete
    zones of this specimen (test unit / upper head / pedestal) — each zone's own modulus rides on
    its material, not on its strut area.
  * The balance can match the normal-strain energy or the shear energy, not both, unless nu equals
    `nu_consistent` — ~0.18 for the horizon=1.5 (8-neighbour) grid, close enough to concrete's 0.20
    that the residual shear-stiffness error is small here. `nu_consistent` is NOT the lattice's
    Poisson ratio (that is `nu_effective` ~ 0.41, and the lattice is cubic-symmetric rather than
    isotropic at any nu — D53); `report_calibration()` prints it so the assumption stays visible.
"""

from __future__ import annotations

from dataclasses import replace

from rclattice.builders import build_lattice_rc
from rclattice.model import UniaxialMaterial
from rclattice.calibration import EnergyBalanceResult, energy_balance_rectangle
from rclattice.materials import (
    bond_slip_plain,
    concrete_uniaxial_elastic,
    concrete_uniaxial_regularized,
    steel_uniaxial,
    steel_uniaxial_elastic,
)

from specimen import (
    ANCHORAGE_DEPTH, GF, GRADES, HORIZON, HW, LW, MESH, NU, TEST_UNIT, TW, check_mesh_alignment,
    rebars, wall_problem, zone_of,
)

ANCHOR_STIFFNESS = 1.0e6          # N/mm per hook node: a mechanical anchorage, not a friction law


def calibrate(*, mesh_size: float = MESH, horizon: float = HORIZON) -> EnergyBalanceResult:
    """Aydin's energy balance on a wall-sized patch of the working grid.

    The balance is run over the WALL rectangle (the member being homogenised) rather than the
    full wall+pedestal domain: the pedestal is a stiffness device, not part of the material being
    calibrated, and its re-entrant corner would bias the strut sum. Because the result is a
    property of (mesh_size, horizon, nu, thickness) alone, it transfers to the compound model.
    """
    return energy_balance_rectangle(LW, HW, mesh_size, E=TEST_UNIT.E, nu=NU, thickness=TW,
                                    horizon=horizon)


def report_calibration(cal: EnergyBalanceResult, *, mesh_size: float = MESH,
                       horizon: float = HORIZON) -> None:
    """Print the calibration outcome: the strut AREA, and the axial rigidity EA it gives each zone.

    `A_t` alone is not the property the struts are built with — a truss element's stiffness is
    `EA/L`, so the number that actually enters the model is EA, and it differs per zone even though
    the area does not. Aydin's balance returns EA and divides by E only to make the result
    transferable (D47), so reporting EA is reporting the calibration's own output.

    Three things this makes visible that the area hides:
      * EA is per ZONE. One area serves all three casts, but the test unit's struts are 1.6x softer
        than the loading head's and 5.8x softer than the pedestal's.
      * The pedestal's E is an EQUIVALENT modulus (`E * PED_W/TW`), so its EA is deliberately not a
        material property — it stands in for a block 800 mm wide in a 200 mm-thick plane model.
      * EA/L, not EA, is the stiffness: diagonal struts are sqrt(2) longer than orthogonal ones and
        so are softer by that factor, from the same EA.
    """
    nominal = mesh_size * TW
    print(f"Aydin energy balance (horizon {horizon}, nu = {cal.nu:.2f}): "
          f"A_t = {cal.area:,.1f} mm^2 = {cal.area / nominal:.4f} * (thickness * mesh); "
          f"nu_consistent = {cal.nu_consistent:.3f}")
    print(f"  concrete strut axial rigidity  EA = E * A_t   "
          f"[orthogonal L = {mesh_size:.0f} mm, diagonal L = {mesh_size * 2 ** 0.5:.1f} mm]")
    for zone, grade in GRADES.items():
        ea = grade.E * cal.area
        note = "  (equivalent modulus, E * PED_W/TW)" if zone == "pedestal" else ""
        print(f"    {zone:<10s} E = {grade.E:>9,.0f} MPa   EA = {ea:.4g} N   "
              f"EA/L = {ea / mesh_size:.4g} / {ea / (mesh_size * 2 ** 0.5):.4g} N/mm{note}")


def wall_lattice(area: float, *, mesh_size: float = MESH, horizon: float = HORIZON):
    """The calibrated ELASTIC RC lattice: per-zone linear concrete struts + linear steel rebar.

    Every concrete strut gets the uniform calibrated `area` and its zone's `Elastic` material;
    rebar struts keep their physical bar areas and a linear steel material, so the whole model is
    linear and its tangent IS its secant.
    """
    check_mesh_alignment(mesh_size)
    model, _edges = build_lattice_rc(
        wall_problem(), mesh_size,
        material_for=lambda zone, _length: concrete_uniaxial_elastic(GRADES[zone], 0),
        zone_of=zone_of,
        rebars=rebars(),
        strut_area=area,
        horizon=horizon,
        rebar_material=steel_uniaxial_elastic,
    )
    return model


def bar_diameter(rb) -> float:
    """Bar diameter (mm) from the steel grade name ('phi14' -> 14.0)."""
    name = rb.steel.name
    if not name.startswith("phi"):
        raise ValueError(f"cannot read a bar diameter from steel grade {name!r}")
    return float(name[3:])


def plain_bond_slip(*, coeff: float = 0.3, elastic: bool = False, scale: float = 1.0):
    """D130: the `bond_slip` law for SW-NC-FF's PLAIN vertical bars.

    A bar line here stands for several bars (both curtains collapsed onto one in-plane line), so
    its bond perimeter is n * pi * d = 4 * A / d for n bars of diameter d. The bond strength follows
    the concrete the node sits in — the test-unit cast in the wall, the stronger pedestal where the
    bars anchor, which is where the test's rocking came from (Sahinkaya et al. 2025, Sec. 3).
    `scale` multiplies the spring force (the limit test: a huge scale must reproduce perfect bond).
    """
    def _slip(rb, trib, zone=None):
        if zone == "anchorage":
            # D132: the 90-degree hook in the pedestal is a MECHANICAL anchorage. The paper: bars
            # "well-anchored within the pedestal", and they reached ~1.5% strain, so the hooks held.
            # A friction law on the hook leg let the leg slide along itself and the corner unbend
            # (8.4 mm at 2% drift), pulling the whole bar out before it could yield.
            return [UniaxialMaterial(0, "Elastic", (ANCHOR_STIFFNESS,))], ANCHOR_STIFFNESS
        perimeter = 4.0 * rb.area / bar_diameter(rb)
        mats, k0 = bond_slip_plain(GRADES[zone].fc, perimeter, trib, 0, coeff=coeff, elastic=elastic)
        if scale != 1.0:
            m = mats[-1]
            if m.mtype == "Elastic":
                m.args = (m.args[0] * scale,)
            else:
                m.args = tuple(v * scale if i in (0, 2, 4, 6, 8, 10) else v
                               for i, v in enumerate(m.args))
            k0 *= scale
        return mats, k0
    return _slip


def nonlinear_wall_lattice(area: float, *, mesh_size: float = MESH, horizon: float = HORIZON,
                           compression: str = "crushing", gf_factor: float = 1.0,
                           strut_element: str = "Truss", bond: str = "perfect",
                           bond_coeff: float = 0.3, bond_scale: float = 1.0,
                           bond_transverse: float = 1.0e5, joint_ft_factor: float | None = None,
                           anchor_hooks: bool = True):
    """The calibrated NONLINEAR RC lattice for the cyclic study: Concrete02 struts + Steel02 rebar.

    `strut_element` is "Truss" (small displacement, the default every earlier run used) or
    "corotTruss": equilibrium in the deformed shape, so the 600 kN axial load produces its P-delta
    moment (advisor decision 2026-11-26). The axial load itself stays a constant vertical force.

    Strut areas still come from Aydin's ELASTIC energy balance — that calibration fixes the initial
    tangent and is unchanged by what happens after cracking.

    TENSION follows Aydin's principle exactly: a softening branch whose strain axis is scaled by the
    strut LENGTH so the stress-crack-opening curve, and hence the fracture energy per unit crack
    area, is the same for every strut. Aydin does this by multiplying his multilinear strain
    multipliers a1,a2,a3 by d/L (his Sec. 2.2); `concrete_uniaxial_regularized` (D20) does it by
    sizing the softening slope as `Ets = ft^2*L/(2*Gf)`. Same crack-band idea; his backbone is
    trilinear where Concrete02's is bilinear.

    COMPRESSION is where this DEPARTS from Aydin, deliberately:
      * `"crushing"` (default) — the real Concrete02 compression backbone, regularized in the same
        crack-band way. Needed because this specimen fails by concrete core crushing, which is the
        whole point of the cyclic test.
      * `"elastic"` — Aydin's literal assumption (his Sec. 2.2: compression is elastic and
        uncalibrated). Kept selectable so the cost of that assumption is measurable rather than
        argued about; it is imposed by pushing the crushing strain far out of range.

    The pedestal stays LINEAR in both modes: it is a stiffness device standing in for a block the
    test measured as effectively rigid, and its equivalent modulus already encodes a thickness it
    does not physically have — a nonlinear law on those struts would be meaningless.

    `gf_factor` scales the tensile fracture energy of every concrete zone. It exists because the
    plain-concrete MC90 values in `specimen.GF` understate what concrete EMBEDDED in reinforcement
    does: between cracks the bars carry load across the crack, so the effective softening of the
    concrete is far gentler than a plain coupon's — the tension-stiffening effect that smeared-crack
    RC models represent the same way. Raising it also delays the numerical mechanism that ends these
    runs (cracked tension-side nodes losing their lateral bracing), so it is BOTH a physical
    correction and a stabiliser; keep it modest and report it, since it is the one knob here that
    can quietly buy convergence at the price of strength.

    `bond` (D130): "perfect" (default — every run before 2026-11-28) shares nodes between bars and
    concrete; "plain" gives the VERTICAL bars (role "longitudinal": boundary + web, through the wall
    and down their hooked anchorage in the pedestal) coincident steel nodes tied back by plain-bar
    bond-slip springs (`plain_bond_slip`, `materials.bond_slip_plain`, tau_max = `bond_coeff` *
    sqrt(fc)). Horizontals, ties and head bars keep perfect bond: they are anchored by hooks, and a
    straight-bar slip law on them is an artefact (D124). The hook leg's transverse spring is what
    anchors the bar end, standing in for the bend's bearing on the concrete.

    `joint_ft_factor` (D131, default None = monolithic, every run before): a COLD JOINT at the
    wall-pedestal interface. The wall was cast on the hardened pedestal, so the base section is a
    construction joint with little tensile strength, which is where the test's single rocking crack
    opened. The struts of the first row above the pedestal (0 < y_mid < mesh) get the test-unit
    grade with f_t and G_f scaled by this factor; compression is unchanged. The paper gives no joint
    strength, so the factor is an ASSUMPTION to vary, not data. Its compressive fracture energy
    stays the monolithic one (the first version scaled it too, D132).

    `anchor_hooks` (D132, default True; only with bond="plain"): the hook level (y <= -500, the
    90-degree hook in the pedestal) is a mechanical anchorage — stiff springs, not the friction law.
    False reproduces the D131 runs, whose hooks slid.
    """
    if bond not in ("perfect", "plain"):
        raise ValueError(f"bond must be 'perfect' or 'plain', got {bond!r}")
    if compression not in ("crushing", "elastic"):
        raise ValueError(f"compression must be 'crushing' or 'elastic', got {compression!r}")
    check_mesh_alignment(mesh_size)

    def material_for(zone: str, length: float):
        if zone in ("pedestal", "anchorage"):
            return concrete_uniaxial_elastic(GRADES["pedestal"], 0)
        if zone == "joint":
            base = GRADES["test-unit"]
            grade = replace(base, name="joint", ft=base.ft * joint_ft_factor)
            gf = GF["test-unit"] * gf_factor * joint_ft_factor
            gfc = 250.0 * GF["test-unit"] * gf_factor     # compression UNCHANGED (D132 fix)
        else:
            grade = GRADES[zone]
            gf = GF[zone] * gf_factor
            gfc = 250.0 * gf
        if compression == "elastic":
            # Aydin: compression never crushes. Push epsU far out and hold the plateau at fc.
            grade = replace(grade, fcu=grade.fc, epsU=1.0)
        return concrete_uniaxial_regularized(grade, 0, length, Gf=gf, Gfc=gfc,
                                             residual_ratio=0.2)

    def zone_fn(x: float, y: float) -> str:
        if joint_ft_factor is not None and 0.0 < y < mesh_size:
            return "joint"
        if bond == "plain" and anchor_hooks and y <= -ANCHORAGE_DEPTH + 1e-6:
            # the hook level: bar nodes here get the anchorage spring; struts here are pedestal
            return "anchorage"
        return zone_of(x, y)

    extra = {}
    if bond == "plain":
        extra = dict(bond_slip=plain_bond_slip(coeff=bond_coeff, scale=bond_scale),
                     bond_slip_bars=lambda rb: rb.role == "longitudinal",
                     bond_slip_transverse=bond_transverse)

    model, _edges = build_lattice_rc(
        wall_problem(), mesh_size,
        material_for=material_for,
        zone_of=zone_fn,
        rebars=rebars(),
        strut_area=area,
        horizon=horizon,
        rebar_material=steel_uniaxial,
        strut_element=strut_element,
        **extra,
    )
    return model


def gross_inertia() -> float:
    """Second moment of the plain concrete section about its in-plane bending axis."""
    return TW * LW ** 3 / 12.0


def transformed_inertia() -> float:
    """Gross concrete I plus the reinforcement's (n-1)*A*x^2, uncracked transformed section.

    Only the VERTICAL bars count: a horizontal cut through the wall severs them, so they carry
    flexural stress. The horizontal web bars run parallel to that cut and contribute nothing to I
    (they do stiffen the wall in shear, which this hand check does not attempt to transform).

    This matters far more than usual here — the specimen's low-strength test-unit concrete gives a
    modular ratio n = Es/Ec of about 12-14, so the boundary groups alone add roughly a fifth of the
    gross stiffness. Comparing a REINFORCED lattice against a plain-concrete section would
    understate the target by that much.
    """
    inertia = gross_inertia()
    for rb in rebars():
        # Test the LAST segment, not first-to-last: a hooked bar starts at its hook toe in the
        # pedestal, so comparing path endpoints would misread every longitudinal bar as horizontal.
        (xa, _ya), (xb, _yb) = rb.path[-2], rb.path[-1]
        if abs(xb - xa) > 1e-9:          # horizontal bar — parallel to the cut, no contribution
            continue
        n = rb.steel.E0 / TEST_UNIT.E
        inertia += (n - 1.0) * rb.area * xb * xb
    return inertia


def cantilever_stiffness(*, shear_span: float, inertia: float, kappa: float = 1.2) -> tuple[float, float]:
    """Fixed-base elastic cantilever tip stiffness: (K in N/mm, shear share of the flexibility).

    The independent hand check for the calibration — Euler-Bernoulli flexure on `inertia` plus a
    Timoshenko shear term on the gross web area.
    """
    E = TEST_UNIT.E
    G = E / (2.0 * (1.0 + NU))
    flex = shear_span ** 3 / (3.0 * E * inertia)
    shear = kappa * shear_span / (G * TW * LW)
    return 1.0 / (flex + shear), shear / (flex + shear)
