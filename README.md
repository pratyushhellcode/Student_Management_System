# Student Management System

A comprehensive application for managing student records, featuring both a Graphical User Interface (GUI) and a Command Line Interface (CLI). Built with Python and SQLite.

## Features

*   **CRUD Operations**: Create, Read, Update, and Delete student records.
*   **Dual Interface**:
    *   **GUI**: User-friendly interface built with `tkinter` for easy interaction.
    *   **CLI**: robust command-line interface for quick operations.
*   **Persistent Storage**: Uses SQLite (`students.db`) to store data reliably.
*   **Data Management**: Handles Student ID, Name, Age, Grade, and Email.

## Prerequisites

*   Python 3.x
*   `tkinter` (usually included with Python installations)

## Installation

1.  Clone the repository:
    ```bash
    git clone <repository-url>
    cd StudentManagementSystem
    ```

## Usage

### Running the GUI Application
To launch the graphical interface:
```bash
python gui_main.py
```

### Running the CLI Application
To use the command-line interface:
```bash
python main.py
```

## Project Structure

*   `gui_main.py`: Main entry point for the GUI application.
*   `main.py`: Main entry point for the CLI application.
*   `student.py`: Contains the `StudentManager` class for logic and database interactions.
*   `database.py`: Handles database connection and table creation.
*   `students.db`: SQLite database file (created automatically).
