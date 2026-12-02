
def generate_test_cases(risk_level):
    """
    Generate test inputs according to transformation risk.
    Input format:
        First line: number of elements
        Second line: array elements
    """

    basic_cases = [
        "5\n1 2 3 4 5\n",
        "3\n10 20 30\n",
        "1\n100\n"
    ]

    medium_cases = basic_cases + [
        "2\n-5 5\n",
        "4\n0 0 0 0\n",
        "5\n-1 -2 -3 -4 -5\n",
        "6\n1 1 1 1 1 1\n",
        "3\n2147483647 0 -2147483647\n",
        "2\n1000 -1000\n",
        "10\n1 2 3 4 5 6 7 8 9 10\n"
    ]

    high_cases = medium_cases + [
        "100\n" + " ".join(["1"] * 100) + "\n",
        "100\n" + " ".join(["-1"] * 100) + "\n",
        "100\n" + " ".join(["0"] * 100) + "\n",
        "100\n" + " ".join(["2"] * 100) + "\n",
        "100\n" + " ".join(["-2"] * 100) + "\n",
        "100\n" + " ".join(str(i) for i in range(1, 101)) + "\n",
        "100\n" + " ".join(str(-i) for i in range(1, 101)) + "\n",
        "50\n" + " ".join(["10", "-10"] * 25) + "\n",
        "50\n" + " ".join(["5"] * 25 + ["-5"] * 25) + "\n",
        "25\n" + " ".join(str(i * 10) for i in range(1, 26)) + "\n",
        "25\n" + " ".join(str(-i * 10) for i in range(1, 26)) + "\n",
        "75\n" + " ".join(["3"] * 75) + "\n",
        "75\n" + " ".join(["-3"] * 75) + "\n"
         "10\n" + " ".join(["100"] * 10) + "\n",
        "10\n" + " ".join(["-100"] * 10) + "\n"
    ]
    high_cases.append("1\n2147483647\n")

    risk_level = risk_level.upper()

    if risk_level == "LOW":
        return basic_cases

    elif risk_level == "MEDIUM":
        return medium_cases

    elif risk_level == "HIGH":
        return high_cases

    else:
        raise ValueError(f"Unknown risk level: {risk_level}")
