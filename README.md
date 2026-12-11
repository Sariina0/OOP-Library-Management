# 📚 Library Management System

A command-line Library Management System developed with Python, using Object-Oriented Programming (OOP), modular architecture, input validation, custom exception handling, and comprehensive automated testing with Pytest.

The application provides functionality for managing books, users, borrowing operations, book searches, and price calculations.

The project focuses on software design principles, code organization, reliability, maintainability, and automated testing.

---

## 🎯 Project Overview

The Library Management System provides an interactive environment for managing library operations.

Its main components include:

- Book Management
- User Management
- Borrowing and Returning Operations
- Book Search
- Price Calculation
- Input Validation
- Exception Handling

The application is designed using separate modules and classes, each responsible for a specific part of the system.

---

## ✨ Features

### 📖 Book Management
- Add new books.
- Remove existing books.
- Display all registered books.
- Check book availability.
- Compare two books.
- Calculate book title length.
- Apply discounts to book prices.

### 👥 User Management
- Register new users.
- Display registered users.
- Select an active user.
- Remove users.
- Track borrowed books for each user.

### 🔄 Borrowing System
- Borrow available books.
- Return borrowed books.
- Prevent borrowing unavailable books.
- Prevent duplicate borrowing by the same user.
- Prevent removing books that are currently borrowed.
- Prevent removing users who still have borrowed books.
- Track borrowing information and book availability.

### 🔍 Search System
- Search books by title.
- Search books by author.
- Perform case-insensitive searches.

### 💰 Price Utilities
- Apply discounts to book prices.
- Calculate the total price of multiple books.
- Use `Decimal` for accurate monetary calculations.

---

## 🏗️ Project Architecture

The project follows a modular architecture based on separation of responsibilities.

### Directory Structure

```text
library/
│
├── models/
│   ├── __init__.py
│   ├── book.py
│   ├── user.py
│   └── library.py
│
├── validation/
│   ├── __init__.py
│   └── validators.py
│
├── tests/
│   ├── conftest.py
│   ├── test_book.py
│   ├── test_library.py
│   ├── test_search.py
│   ├── test_user.py
│   ├── test_utils.py
│   ├── test_validators.py
│   ├── test_monkeypatch.py
│   ├── test_integration.py
│   └── test_main.py
│
├── exceptions.py
├── main.py
├── search.py
├── utils.py
├── mock_practice.py
└── README.md
```

### Module Responsibilities

| Module | Responsibility |
|---|---|
| `models/book.py` | Book representation, validation, and comparison. |
| `models/user.py` | User representation and borrowed book management. |
| `models/library.py` | Managing books, users, and borrowing operations. |
| `validation/validators.py` | Reusable input validation functions. |
| `exceptions.py` | Application-specific exceptions. |
| `search.py` | Book searching functionality. |
| `utils.py` | Utility functions and price calculations. |
| `main.py` | Command-line interface and application execution. |
| `tests/` | Automated unit, integration, and application tests. |
| `mock_practice.py` | Mock testing practice. |

---

## 🧠 Object-Oriented Design

The application uses several classes to organize its functionality.

### Book

Represents a book with attributes such as:

- Title
- Author
- Price

Also handles validation and comparison behavior.

### User

Represents a library user and manages the books borrowed by that user.

### Library

Acts as the central component of the system.

Responsibilities:

- Book registration and removal.
- User registration and removal.
- Borrowing and returning operations.
- Book availability management.
- Managing relationships between users and books.

### SearchEngine

Provides a dedicated component for searching books, keeping search functionality separate from the main Library class.

### Design Principles

The architecture emphasizes:

- Encapsulation
- Separation of Responsibilities
- Modular Design
- Code Reusability
- Maintainability
- Testability

---

## 🛡️ Validation and Exception Handling

A dedicated validation module handles input validation throughout the application.

### Input Validation

The application validates:

- Book titles and authors.
- User names.
- Book prices.
- Identifiers.
- Invalid and unexpected input values.

### Custom Exceptions

| Exception | Description |
|---|---|
| `ValidationError` | Raised when input data is invalid. |
| `NotFoundError` | Raised when a requested book or user does not exist. |
| `LoanError` | Raised when a borrowing or returning operation violates application rules. |

### Decimal for Financial Calculations

The application uses Python's `Decimal` type instead of floating-point numbers to avoid common precision issues in monetary calculations.

---

## 🧪 Automated Testing

The project uses **Pytest** for automated testing.

The test suite covers individual components, application behavior, and interactions between multiple components.

### Testing Concepts

| Concept | Description |
|---|---|
| Assertions | Verify expected results. |
| `pytest.raises` | Verify expected exceptions. |
| Fixtures | Provide reusable test data and objects. |
| `conftest.py` | Manage shared fixtures. |
| Parametrize | Execute tests with multiple input values. |
| Custom Test IDs | Improve parametrized test identification. |
| Skip / Skipif | Skip tests under specific conditions. |
| Xfail | Mark expected failures. |
| Mock | Replace dependencies with controlled objects. |
| Patch | Temporarily replace objects or functions. |
| Monkeypatch | Modify attributes, environment variables, and objects during tests. |
| Integration Testing | Test interactions between application components. |
| Coverage | Measure executed application statements. |

### Testing Levels

**Unit Testing**

Tests individual classes and functions independently.

**Integration Testing**

Tests interactions between multiple application components.

**Application Testing**

Tests the command-line application and its execution flow, including the main entry point.

---

## 📊 Test Coverage

Testing coverage was measured using `pytest-cov`.

### Coverage Summary

| Metric | Result |
|---|---:|
| Total Statements | 429 |
| Missed Statements | 0 |
| Total Coverage | **100%** |

### Detailed Coverage Report

| Module | Statements | Missed | Coverage |
|---|---:|---:|---:|
| `exceptions.py` | 11 | 0 | 100% |
| `main.py` | 133 | 0 | 100% |
| `models/__init__.py` | 4 | 0 | 100% |
| `models/book.py` | 51 | 0 | 100% |
| `models/library.py` | 91 | 0 | 100% |
| `models/user.py` | 53 | 0 | 100% |
| `search.py` | 11 | 0 | 100% |
| `utils.py` | 10 | 0 | 100% |
| `validation/__init__.py` | 0 | 0 | 100% |
| `validation/validators.py` | 65 | 0 | 100% |
| **TOTAL** | **429** | **0** | **100%** |

**Note:** 100% statement coverage means every measurable application statement was executed at least once. It does not guarantee that the application is completely free of bugs.

---

## ⚙️ Installation and Execution

### Requirements

- Python 3.12+
- pip

### 1. Clone the Repository

```bash
git clone <YOUR_REPOSITORY_URL>
```

### 2. Navigate to the Project Directory

```bash
cd library
```

### 3. Run the Application

```bash
python main.py
```

The application starts an interactive command-line menu.

---

## 🧪 Running Tests

### Install Testing Dependencies

```bash
python -m pip install pytest pytest-cov
```

### Run All Tests

```bash
python -m pytest
```

### Run Tests with Coverage

```bash
python -m pytest --cov=main --cov=models --cov=validation --cov=search --cov=utils --cov=exceptions --cov-report=term-missing
```

---

## 🔮 Future Improvements

Potential future extensions include:

- Database integration for persistent storage.
- User authentication and authorization.
- Borrowing history and due dates.
- Book categories and advanced filtering.
- Graphical user interface.
- Web-based interface.
- REST API development using FastAPI.

---

## 📌 Technologies Used

- **Python 3.12+** — Core programming language.
- **Object-Oriented Programming** — Application design.
- **Pytest** — Automated testing.
- **pytest-cov** — Code coverage measurement.
- **Decimal** — Accurate monetary calculations.

---