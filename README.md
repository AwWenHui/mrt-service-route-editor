# MRT Service Route Editor

A Python-based MRT Service Route Editor developed using Object-Oriented Programming (OOP) and fundamental data structures. The project uses a doubly linked list to manage MRT stations and a stack-based undo mechanism to reverse route modifications.

**Course:** Data Structures & Algorithms, Diploma in Applied AI & Analytics, Singapore Polytechnic  
**Tools:** Python

## Project Goal

The project aimed to develop a route editor that allows users to modify MRT station routes while maintaining the order and connections between stations.

The system was designed to:
- Manage MRT stations through insertion, deletion, replacement and block movement.
- Support undo functionality to reverse previous route modifications.
- Display routes in both forward and reverse directions.
- Validate station information and handle invalid inputs.
- Load station details and route information from external files.

## Project Overview & Key Features

| Feature | Description |
|---|---|
| Station Management | Search, insert, delete and replace MRT stations. |
| Block Movement | Move consecutive groups of stations while preserving their original order. |
| Undo Functionality | Reverse previous insert, delete, replace and move operations. |
| Route Traversal | Display the MRT route in forward and reverse directions. |
| Data Validation | Validate station codes and handle invalid inputs. |
| File Handling | Load station information from CSV files and MRT routes from TXT files. |

## Technical Implementation

The project applies several fundamental data structures to manage route modifications efficiently.

| Component | Implementation |
|---|---|
| Programming Language | Python |
| Object-Oriented Programming | `StationStop`, `ServiceRoute` and `UndoStack` classes |
| Main Data Structure | Doubly Linked List |
| Undo Mechanism | Stack (LIFO) |
| Station Lookup | Dictionary |
| Undo Records | Tuple |
| File Handling | CSV and TXT |

### Data Structures Used

**Doubly Linked List**
- Each station is represented by a node containing references to the previous and next stations.
- Supports route modifications without shifting other nodes.

**Stack**
- Stores compact undo records for successful route modifications.
- Uses Last In, First Out (LIFO) behaviour so the most recent operation is reversed first.

**Dictionary**
- Stores station details using station codes as keys for efficient lookup.

**Tuple**
- Groups the information required to reverse individual operations without storing the entire route.

## Testing and Validation

The implementation was tested using both the supplied demonstration route and a personal MRT route.

Testing covered:
- Station insertion, deletion and replacement.
- Moving consecutive blocks of stations.
- Undoing successful operations in reverse order.
- Forward and reverse route traversal.
- Handling duplicate station codes while preserving distinct node identities.
- Invalid station codes and data types.
- Undo operations when the history is empty.

## Skills Demonstrated

- Python Programming
- Object-Oriented Programming (OOP)
- Data Structures and Algorithms
- Doubly Linked Lists
- Stack and LIFO Operations
- Time and Space Complexity Analysis
- Input Validation and File Handling

## Outcome

Successfully developed a functional MRT Service Route Editor supporting station insertion, deletion, replacement and block movement using a doubly linked list.

Implemented a stack-based undo mechanism using compact operation records, allowing previous modifications to be reversed while preserving the identity of existing station nodes.

The project demonstrated the application of data structures, object-oriented programming and input validation in a working route management system.

## Repository Structure

```text
mrt-service-route-editor/
├── main.py
├── station_data.csv
├── route_1.txt
├── personal_route.txt
├── README.md
└── .gitignore
```

## How to Run

1. Clone the repository:

```bash
git clone https://github.com/AwWenHui/mrt-service-route-editor.git
```

2. Navigate to the project folder:

```bash
cd mrt-service-route-editor
```

3. Run the program:

```bash
python main.py
```

Ensure that the CSV and TXT files are in the same directory as `main.py`.
