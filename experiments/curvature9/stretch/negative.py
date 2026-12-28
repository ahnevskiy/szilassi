"""Delete each blocking clause separately and require that RUP checking fails."""

from audit_cnf import COMBO, generate, rup

if __name__ == "__main__":
    for key in ["mizhaev", "rost-vigh"]:
        base, _, nblock = generate(key)
        for i in range(-nblock, 0):
            missing = base.copy()
            del missing[i]
            try:
                rup(missing, COMBO / (key + ".rup"))
            except AssertionError as error:
                message, step, clause = error.args[0]
                assert message == "Not reverse unit propagating"
                print(key, "omitted", i, "first rejected RUP step", step)
            else:
                raise RuntimeError("checker failed to detect false proof")
