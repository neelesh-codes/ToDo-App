# Overview

This is a simple todo list application built with Streamlit. It provides a modern web-based GUI for creating, viewing, and deleting todo items that are persisted to a local JSON file. The application supports up to 30 todos and provides a clean, user-friendly interface for managing personal tasks.

# User Preferences

Preferred communication style: Simple, everyday language.

# System Architecture

## Frontend Architecture
**Framework**: Streamlit
- **Rationale**: Streamlit provides a simple, Python-native way to create modern web interfaces without requiring HTML/CSS/JavaScript knowledge
- **Pros**: Rapid development, minimal code, automatic UI updates, built-in state management, beautiful default styling
- **Cons**: Limited customization compared to traditional web frameworks, server-side rendering only
- **Port Configuration**: Runs on port 5000 with 0.0.0.0 binding for web preview compatibility

## Backend Architecture
**Type**: Monolithic Python application
- **Structure**: Single `main.py` file contains all application logic
- **Design Pattern**: Functional programming approach with discrete functions for each operation (load, save, add, delete, get_next_number)
- **Rationale**: For a simple todo application, a monolithic structure keeps complexity low and maintenance straightforward
- **Pros**: Easy to understand, no network overhead, simple deployment
- **Cons**: Not scalable for multi-user scenarios, limited separation of concerns

## Data Storage
**Solution**: Local JSON file (`todo.json`)
- **Schema**: Dictionary with keys in format "todo{number}" mapping to todo text strings
- **Persistence**: File-based storage using Python's built-in JSON module
- **Rationale**: Lightweight persistence suitable for single-user applications without database overhead
- **Pros**: No database server required, human-readable format, simple backup/restore
- **Cons**: No concurrent access support, no built-in indexing, file corruption risk, not suitable for multi-user scenarios
- **Error Handling**: Gracefully handles missing files, malformed JSON, and invalid keys

## Data Model
The application uses a simple key-value structure:
- **Keys**: String format "todo{number}" where number is an integer (e.g., "todo1", "todo2")
- **Values**: String containing the todo item text
- **Numbering**: Sequential numbering system with `get_next_todo_number()` function to find next available number
- **Malformed Keys**: Keys that don't follow the "todo{number}" pattern are sorted to the end and displayed with a warning indicator

## Key Features
1. **Add Todos**: Form-based input with validation (no empty todos allowed)
2. **View Todos**: Sorted list display with proper handling of malformed keys
3. **Delete Todos**: One-click deletion with success/error feedback
4. **Statistics**: Real-time display of total todos and remaining slots (out of 30)
5. **Persistence**: Automatic saving to JSON file after every add/delete operation
6. **State Management**: Streamlit session state with reload from disk on every render for consistency
7. **Error Handling**: Robust handling of malformed data, missing files, and edge cases

## Technical Implementation Details
- **Snapshot Iteration**: Uses list snapshots to prevent in-loop mutation errors when deleting todos
- **Safe Sorting**: Implements safe_sort_key function that returns float('inf') for malformed keys, ensuring stable ordering
- **State Consistency**: Reloads todos from disk at the start of each render to ensure UI reflects persisted state
- **User Feedback**: Accurate success/error messages for all operations

# External Dependencies

## Python Packages
- **streamlit**: Web framework for creating the user interface (v1.51.0)
  - Includes dependencies: pandas, numpy, pillow, pyarrow, altair, and others
- **json** (built-in): Data serialization for persisting todos
- **os** (built-in): File system operations to check if todo file exists

## External Services
None - this is a fully self-contained application with no external API calls or third-party service integrations.

## Database
None - uses local file-based storage instead of a database system.

# Recent Changes

## November 22, 2025
- Transformed application from CLI-based to web-based GUI using Streamlit
- Completed the previously incomplete `delete_todo` function
- Added helper functions: `load_todos`, `save_todos`, `get_next_todo_number`
- Implemented robust error handling for malformed keys and edge cases
- Added snapshot-based iteration to prevent in-loop mutation errors
- Configured workflow to run Streamlit on port 5000 for web preview
- Added visual statistics display showing total todos and remaining slots
