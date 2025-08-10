### Project: SauceDemoUI

#### **Dependencies Installation**
1. **Python and Pip**:
   - Ensure Python 3.12 or later is installed.
   - Install `pip` (Python package manager) if not already available.

2. ### Virtual Environment Creation and Activation Commands:

#### **Windows**:
1. **Create**:
   ```bash
   python -m venv venv
   ```
2. **Activate**:
   ```bash
   venv\Scripts\activate
   ```

#### **macOS/Linux**:
1. **Create**:
   ```bash
   python3 -m venv venv
   ```
2. **Activate**:
   ```bash
   source venv/bin/activate
   ```

3**Install Required Packages**:
   - Run the following command to install dependencies:
     ```bash
     pip install -r requirements.txt
     ```


#### **How to Run the Project**
1. **Run Tests**:
   - Use `pytest` to execute the test suite:
     ```bash
     pytest ./tests/TestE2E.py -s -v --html=./reports/report.html
     ```

#### **Logs and Reports**
1. **Logs**:
   - Logs are generated in the `log/` directory.
   - Example log file: `log/logfile.log`.

2. **Reports**:
   - HTML test reports are generated in the `reports/` directory.
   - Example report file: `reports/report.html`.

#### **Notes**
- Ensure the `saucedemo_url` is correctly configured in the `config/config_helper.py` file.