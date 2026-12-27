# 🖨️ Linux-Based Network Print Server

### Centralized Physical Printing, PDF Management & User Access Control

```{=html}
<p align="center">
```
A Linux-based network printing solution built with Ubuntu, CUPS, Python,
and Flask.
```{=html}
</p>
```

------------------------------------------------------------------------

## 📌 Overview

The **Linux-Based Network Print Server** is an Operating Systems project
that provides a centralized printing environment for multiple users over
a local network.

Built on Ubuntu Linux, the system allows users to submit print requests
remotely from their own computers. It integrates a physical printer for
paper printing and a virtual PDF printer for generating digital
documents. A Python automation system monitors generated PDFs and copies
them to a centralized archive.

A Flask-based web administration panel provides an interface for
managing individual users' access to the PDF printing service.

## 🎯 Project Objectives

-   Establish a centralized network printing environment.
-   Allow multiple users to submit print requests remotely.
-   Integrate a physical printer with an Ubuntu server.
-   Generate PDF documents through a virtual PDF printer.
-   Automatically organize generated PDF files in a central archive.
-   Implement user-based printing access control.
-   Provide a web-based administration interface.
-   Apply practical Operating Systems and networking concepts.

## ✨ Key Features

### 1. Centralized Network Printing

-   Multiple users can access the printing server over a local network.
-   Users can submit documents from their own computers.
-   SSH enables remote server access.
-   SCP provides secure document transfer.
-   CUPS manages incoming print requests.

### 2. Physical Printer Integration

-   A physical printer is connected to the Ubuntu server.
-   Users can submit documents for actual paper printing over the
    network.
-   CUPS manages communication with the connected printer.

### 3. PDF Printing and Generation

-   CUPS-PDF provides a virtual PDF printer.
-   Users can submit documents to the PDF printing queue.
-   Print requests generate digital PDF files in a shared directory.

### 4. Automated PDF Management

-   Python and Watchdog monitor the shared PDF directory.
-   Newly generated PDF files are detected automatically.
-   The script checks file completion before copying.
-   Generated PDFs are copied to a centralized archive.
-   Systemd manages the background monitoring service.

### 5. User Access Control

-   Individual Linux user accounts identify users.
-   A dedicated `printusers` group manages shared-directory access.
-   CUPS maintains an allowed-user list for the PDF printer.
-   A Bash helper script manages PDF printer permissions.
-   Restricted sudo permissions allow the Flask application to invoke
    the designated helper script.

### 6. Web-Based Administration Panel

-   Developed using Python Flask.
-   Provides an administrative login interface.
-   Displays Linux users and their PDF printing permissions.
-   Supports allowing or blocking users from the PDF printing service.

**Note:** The current administration panel manages PDF printer
permissions. Physical printer access is managed separately through CUPS.

------------------------------------------------------------------------

## 🏗️ System Architecture

### A. Printing and PDF Archiving Workflow

``` mermaid
flowchart TD
    A["Client Computer"] --> B["SCP File Transfer"]
    B --> C["Ubuntu Print Server"]
    C --> D["SSH Remote Access"]
    D --> E["CUPS Printing System"]
    E --> F{"Printer Selection"}
    F --> G["Physical Printer"]
    F --> H["CUPS-PDF"]
    H --> I["Shared PDF Directory"]
    I --> J["Python Watchdog"]
    J --> K["Central PDF Archive"]
```

1.  A user selects a document on their computer.
2.  The document is transferred to the Ubuntu server using SCP.
3.  The user connects to the server through SSH.
4.  A print request is submitted to the appropriate CUPS queue.
5.  CUPS processes the request.
6.  The physical printer produces the document, or CUPS-PDF generates a
    digital PDF.
7.  Watchdog detects newly generated PDF files.
8.  The Python automation script copies completed files to the central
    archive.

### B. Administrative Access-Control Workflow

``` mermaid
flowchart TD
    A["Administrator"] --> B["Flask Admin Panel"]
    B --> C["Authentication and Validation"]
    C --> D["Access Management Request"]
    D --> E["Bash Helper Script"]
    E --> F["Restricted Sudo Permission"]
    F --> G["CUPS PDF Access List"]
    G --> H["Updated User Permissions"]
```

1.  The administrator accesses the dashboard.
2.  Flask handles authentication and request validation.
3.  The administrator selects a user and an access-control action.
4.  Flask invokes the restricted Bash helper script.
5.  Sudoers permits the designated helper to execute with elevated
    privileges.
6.  The helper updates the CUPS PDF printer's allowed-user list.

------------------------------------------------------------------------

## 🛠️ Technologies Used

  Technology     Purpose
  -------------- ----------------------------------
  Ubuntu Linux   Server operating system
  CUPS           Centralized print-job management
  CUPS-PDF       Digital PDF generation
  Python         PDF automation
  Watchdog       Directory monitoring
  Flask          Web administration backend
  HTML5          Webpage structure
  CSS3           User interface styling
  Bash           Access-control automation
  SSH            Remote server access
  SCP            Secure file transfer
  Systemd        Background service management
  VirtualBox     Virtualized server environment

------------------------------------------------------------------------

## 📁 Project Structure

``` text
Network_Print_Server_Source_Code/
│
├── Automation/
│   └── copy_pdfs.py
│
├── Flask_Application/
│   ├── app.py
│   ├── templates/
│   │   ├── login.html
│   │   └── dashboard.html
│   └── static/
│       └── style.css
│
├── System_Configuration/
│   ├── cupsd.conf
│   ├── cups-pdf.conf
│   ├── pdf-monitor.service
│   ├── print-access-helper
│   └── print-access-manager
│
└── README.md
```

## ⚙️ System Requirements

### Server

-   Ubuntu Linux.
-   A physical or virtual machine capable of running Ubuntu.
-   CUPS and CUPS-PDF.
-   Python 3.
-   Python Watchdog package.
-   Flask and Flask-WTF.
-   A configured network interface.
-   A CUPS-compatible physical printer for paper printing.

### Client

-   Windows, Linux, or macOS.
-   Network connectivity to the Ubuntu server.
-   SSH and SCP support.
-   Documents in a format supported by the configured printer.

### Virtualization

The development environment uses Oracle VirtualBox to run Ubuntu as a
virtual machine. USB printer integration uses VirtualBox USB passthrough
to make a host-connected printer available to the Ubuntu guest.

------------------------------------------------------------------------

## 💻 Usage

### 1. Transfer a Document to the Server

From a Windows PowerShell client:

``` powershell
scp "$env:USERPROFILE\Downloads\Assignment.pdf" username@SERVER_IP:/home/username/
```

### 2. Connect to the Ubuntu Server

``` powershell
ssh username@SERVER_IP
```

### 3. Submit a PDF Printing Request

``` bash
lp -d PDF /home/username/Assignment.pdf
```

CUPS-PDF generates a PDF document and stores it in the configured shared
directory.

### 4. Submit a Physical Printing Request

``` bash
lp -d PHYSICAL_PRINTER_NAME /home/username/Assignment.pdf
```

Use the actual physical printer queue name configured in CUPS.

### 5. Verify Print Jobs

``` bash
lpstat -o PDF
```

View configured printers:

``` bash
lpstat -p
```

### 6. Check Generated PDF Files

Shared PDF directory:

``` bash
sudo ls -lah /var/spool/cups-pdf/Shared/
```

Central PDF archive:

``` bash
ls -lah ~/Lab_Project/
```

### 7. Monitor the Automation Service

``` bash
systemctl status pdf-monitor.service
```

------------------------------------------------------------------------

## 🔐 Security and Access Management

The project incorporates:

-   Individual Linux user accounts.
-   SSH-based remote access.
-   SCP-based file transfer.
-   Group-based shared-directory permissions.
-   CUPS user access restrictions.
-   A restricted Bash helper script.
-   Sudoers-based command permissions.
-   Flask authentication and request validation.

The access-control mechanism separates Linux group permissions from CUPS
printer submission permissions.

The system is designed for a trusted local network. Additional security
hardening is recommended before production deployment.

------------------------------------------------------------------------

## ⚠️ Current Limitations

1.  **Local Network Environment:** The system is designed primarily for
    a trusted local network.
2.  **Admin Panel Startup:** The Flask application currently requires
    manual startup.
3.  **Physical Printer Access Control:** The web administration panel
    currently manages PDF printer permissions rather than physical
    printer permissions.
4.  **Security Enhancements:** Additional security measures are needed
    for production deployment.
5.  **Network Configuration:** Connectivity depends on the network
    environment and server configuration.
6.  **Scalability:** Larger environments with multiple printers and many
    users require further testing and optimization.

------------------------------------------------------------------------

## 🔮 Future Improvements

-   Integrating physical printer access management into the Admin Panel.
-   Configuring automatic startup for the Flask application.
-   Adding user-wise printing history and activity logs.
-   Developing printing statistics and usage reports.
-   Supporting multiple physical printers.
-   Improving authentication and administrative security.
-   Adding notifications for completed print jobs.
-   Developing a more advanced and responsive dashboard.
-   Exploring deployment in larger institutional and organizational
    networks.

------------------------------------------------------------------------

## 🎓 Learning Outcomes

This project provided practical experience in:

-   Linux operating system administration.
-   Network communication and remote access.
-   Centralized print-job management.
-   Physical printer integration.
-   Linux user and group permissions.
-   Shell scripting and system automation.
-   Python programming and directory monitoring.
-   Flask-based web application development.
-   Systemd service configuration.
-   Network and system troubleshooting.

The project demonstrates how different operating system components and
technologies can work together to solve a practical problem.

------------------------------------------------------------------------

## 🙌 Acknowledgements

This project was developed as part of an academic Operating Systems
project.

Special thanks to our faculty members and teammates for their guidance,
collaboration, and support throughout the development and implementation
process.

------------------------------------------------------------------------

```{=html}
<p align="center">
```
`<strong>`{=html}Built with Linux, Python, and a passion for
learning.`</strong>`{=html} `<br>`{=html} `<sub>`{=html}Linux-Based
Network Print Server \| Operating Systems Project`</sub>`{=html}
```{=html}
</p>
```
### 🏷️ Topics

`linux` `ubuntu` `network-printing` `cups` `python` `flask` `automation`
`operating-systems` `system-administration` `networking`
`shell-scripting` `virtualbox`
