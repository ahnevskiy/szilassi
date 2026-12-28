"""Face-area threshold and the right-hand quadratic term, note 40.

Run python -B -m experiments.evolution.check_area with assertions enabled.
All areas use the unscaled coordinates of note 17.
"""

from decimal import localcontext

from experiments.surfaces.verify import cross, dot, pairs

from .local_peak import BASE, equations, full, geom, norm, reduced, root
from .peak_intervals import PRECISION, D, I, solve, variables

if not __debug__:
    raise RuntimeError("Run without -O.")


def areas(params):
    pts = geom(params)
    result = {}
    for key, cycle in BASE["faces"].items():
        twice = [
            sum(cross(pts[a], pts[b])[j] for a, b in pairs(cycle)) for j in range(3)
        ]
        result[str(key)] = norm(twice) / 2
    assert set(result) == set("0123456")
    assert all(v.v.lo > D(".056") for k, v in result.items() if k != "0")
    assert result["0"].v.hi < D(".055")
    return result


def tangent(constraints, x):
    """Derivative of the parameter vector when x increases at unit speed."""
    indices = [i for i in range(len(constraints) + 1) if i != x]
    matrix = [[f.d[i] for i in indices] for f in constraints]
    speed = solve(matrix, [-f.d[x] for f in constraints])
    speed.insert(x, I(1))
    for f in constraints:
        assert dot(f.d, speed).lo <= 0 <= dot(f.d, speed).hi
    return speed


def certify():
    with localcontext() as ctx:
        ctx.prec = PRECISION
        box, chart = root()
        # Curve in x,z,k. Independently differentiate the fourteen slacks
        # in the full chart, where x is coordinate number eight (zero-based).
        f, g, _, params = reduced(variables(box))
        curve = areas(params)
        speed = tangent([f, g], 0)
        q = variables(chart)
        _, slacks = full(q)
        all_faces = areas(q)
        velocity = tangent(slacks, 8)
        for key in curve:
            face, other = curve[key], all_faces[key]
            rate, control = dot(face.d, speed), dot(other.d, velocity)
            assert max(face.v.lo, other.v.lo) <= min(face.v.hi, other.v.hi)
            assert max(rate.lo, control.lo) <= min(rate.hi, control.hi)
            print("Face", key, "area", face.v, "derivative", rate)
        critical = curve["0"].v
        slope = dot(curve["0"].d, speed)
        assert D(".05455839656311494805956670") < critical.lo
        assert critical.hi < D(".05455839656311494805956671")
        assert D(".46557") < slope.lo <= slope.hi < D(".46558")
        # Note 17, section 4. At stationarity C_xx = grad(f3).W / W_x^2.
        jac = [v.d for v in equations(box)]
        W = cross(jac[0], jac[1])
        assert W[0].sign() != 0
        second = dot(jac[2], W) / (W[0] * W[0])
        assert D("-.111368") < second.lo <= second.hi < D("-.111367")
        coefficient = -second / (2 * slope * slope)
        assert D(".256893265974303535") < coefficient.lo
        assert coefficient.hi < D(".256893265974303536")
        print("Threshold", critical.lo, critical.hi)
        print("Quadratic coefficient", coefficient.lo, coefficient.hi)
        return critical, slope, coefficient


if __name__ == "__main__":
    certify()
