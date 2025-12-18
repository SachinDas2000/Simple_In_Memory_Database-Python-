# Simple In-Memory Database (Python)

## Overview

This project is a simple **in-memory database system** implemented using
Python classes. It demonstrates basic **CRUD operations** (Create, Read,
Update, Delete) along with a **Recycle Bin** mechanism for temporary
data recovery.

The database stores student records containing: - Student Name - Student
Age - Student Roll Number

This project is designed for learning purposes and interview
demonstrations.

------------------------------------------------------------------------

## Features

-   Create and store records in memory
-   Insert new student records with auto-incremented IDs
-   Update existing records
-   Delete records with temporary storage in a recycle bin
-   Automatically remove deleted records from the recycle bin after a
    delay

------------------------------------------------------------------------

## Technologies Used

-   Python 3
-   Built-in libraries (`time`)

------------------------------------------------------------------------

## Code Structure

### Class: `Database`

#### Attributes

-   `database` : Stores active records
-   `Recycle_bin` : Temporarily stores deleted records
-   `auto` : Auto-increment key for records

#### Methods

-   `coloumns(name, age, roll)`\
    Defines the structure of the student data (schema representation).

-   `insert(name, age, roll)`\
    Inserts a new student record into the database.

-   `update(key, value)`\
    Updates an existing record using its key.

-   `delete(key)`\
    Deletes a record and moves it to the recycle bin for 5 seconds
    before permanent deletion.

-   `select()`\
    Returns all active records from the database.

------------------------------------------------------------------------

## How to Run

1.  Make sure Python 3 is installed
2.  Save the code in a `.py` file
3.  Run the file using:

``` bash
python filename.py
```

------------------------------------------------------------------------

## Sample Usage

``` python
obj = Database()
obj.coloumns("student_name", "student_age", "student_roll")
obj.insert("Jay", 29, 101)
obj.insert("Sachin", 25, 100)
obj.insert("Mayur", 25, 100)
print(obj.select())

obj.update(2, ["Aryan", 23, 100])
print(obj.select())

obj.delete(2)
print(obj.select())
```

------------------------------------------------------------------------

## Limitations

-   Data is not persistent (stored only in memory)
-   No input validation
-   Blocking delay using `time.sleep()`

------------------------------------------------------------------------

## Future Improvements

-   Add persistent storage (file or database)
-   Implement non-blocking recycle bin cleanup
-   Support partial updates of records
-   Add search and filter functionality

------------------------------------------------------------------------

## Author

Created for learning and interview preparation purposes.
