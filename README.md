# BMTC Bus Pass Management System

[Open the live demo](https://busspass-pro.onrender.com/)

A college database project that follows a bus pass from the initial application to a printable pass. Passengers choose a route, submit their details and check the status of their request. An administrator reviews the application before the passenger can activate the pass.

The demo runs on Render and may take a minute to wake up. Use fictional details for testing. This is a student project, not an official ticketing service.

## How a pass is issued

1. **Apply.** Choose a route and pass duration. The fare depends on the route and the passenger’s concession category.
2. **Review.** An administrator checks the supporting documents and approves or rejects the request.
3. **Activate.** The passenger completes the demo payment step and downloads a PDF with a QR code.
4. **Verify.** Scanning the QR code opens a page showing the pass status and validity. Passengers can also view their history and request a renewal.

## Screens

| Passenger sign-in | Registration |
| --- | --- |
| ![Passenger sign-in screen](docs/screenshots/01_login_page.png) | ![Passenger registration screen](docs/screenshots/02_register_page.png) |

## Project details

The application uses Flask and MySQL for passenger records, routes, applications and payments. HTML, CSS and JavaScript power the interface. ReportLab generates the printable pass.

[Database diagram](docs/screenshots/er_diagram.png) · [Local setup](docs/setup.md)

Built by [Raghavendra Karakanalli](https://github.com/raghu1821) for BCS403 · Database Management Systems.
