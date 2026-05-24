import os


def run_positive_tests():

    print(
        "\n========== STARTING POSITIVE TEST EXECUTION ==========\n"
    )

    # ==========================================
    # RUN POSITIVE FEATURE
    # ==========================================

    behave_command = (
        "behave "
        "-f allure_behave.formatter:AllureFormatter "
        "-o reports/allure-results "
        "features/positive.feature"
    )

    os.system(
        behave_command
    )

    print(
        "\n========== TEST EXECUTION COMPLETED ==========\n"
    )

    # ==========================================
    # GENERATE ALLURE REPORT
    # ==========================================

    print(
        "\n========== GENERATING ALLURE REPORT ==========\n"
    )

    os.system(
        "rmdir /s /q reports\\allure-report"
    )

    allure_generate_command = (
        "allure generate reports/allure-results "
        "-o reports/allure-report"
    )

    os.system(
        allure_generate_command
    )

    # ==========================================
    # OPEN ALLURE REPORT
    # ==========================================

    print(
        "\n========== OPENING ALLURE REPORT ==========\n"
    )

    os.system(
        "start msedge http://127.0.0.1:5050"
    )

    os.system(
        "start cmd /k allure serve reports/allure-results"
    )


if __name__ == "__main__":

    run_positive_tests()