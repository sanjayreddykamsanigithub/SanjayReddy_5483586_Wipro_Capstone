import os


def run_behave_tests():

    print("\n========== STARTING BDD TEST EXECUTION ==========\n")

    command = (
        "behave "
        "-f allure_behave.formatter:AllureFormatter "
        "-o reports/allure-results"
    )

    os.system(command)

    print("\n========== TEST EXECUTION COMPLETED ==========\n")

    print("\n========== GENERATING ALLURE REPORT ==========\n")

    allure_command = (
        "allure generate reports/allure-results "
        "-o reports/allure-report --clean"
    )

    os.system(allure_command)

    print("\n========== OPENING ALLURE REPORT ==========\n")

    open_command = (
        "allure open reports/allure-report"
    )

    os.system(open_command)


if __name__ == "_main_":

    run_behave_tests()