# source file for control operations
def check_num(n):

    if n > 0:

        return "Positive"

    elif n < 0:

        return "Negative"

    else:

        return "Zero"



def run_loop(items):

    out = []

    for x in items:

        if x is None:

            continue  # Skip None values

        if x == "STOP":

            break     # Stop loop

        out.append(check_num(x))

    return out