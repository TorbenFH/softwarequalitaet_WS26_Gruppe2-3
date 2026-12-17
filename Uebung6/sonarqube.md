#TMMH, BNFT, TNKR, JSOS

https://github.com/fhswf/SWQ26_G2-3_SonarQube

SonarQube ist im MQR Modus -> nicht alle Filter da
Issues 22 (konnten nicht auf Type filtern)
5 Security
9 Reliability
8 Maintanbility

Höchste Severity
- Add password protection to this database (src/S2115.py)
  - A secure password should be used when connecting to a database
- Remove this return value (src/S2115.py)
  - "init" should not return a value
- Remove this return value (src/S2734.py)
  - "init" should not return a value
- Fix this assertion on a tupal literal (src/S2734.py)
  - Assert should not be called on a tuple literal

Haben kein Critical -> machen High
Enable server certificate validation on this SSL/TLS connection (src/S4830.py)
- Verbindungen sollten immer verschlüsselt sein, sonst könnte ein 3. Person den Nachrichtenverkehr mitlesen

Build schlägt fehl (SonarQube)
- Auskommentierter Code lenkt vom eigentlich exisiterenden Code ab. Erzeugt rauschen und da es auskommentiert ist wird es nicht ausgeführt, veraltet schnell -> wird invalid
