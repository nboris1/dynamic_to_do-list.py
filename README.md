# Simple Terminal To-Do List

A lightweight command-line interface (CLI) application built in Python to manage, view, and save your daily tasks.

## Features

- **Add Tasks:** Quickly add new tasks to your active list.
- **View Tasks:** Display your current list with numbered formatting.
- **Auto-Save & Exit:** Export your tasks directly to a text file in the same directory before closing.

## File Structure

The script automatically detects its location and creates the save file in the exact same directory:
```text
├── to_do_list.py      # Your Python script
└── to-do_list.txt     # Generated automatically when you type 'SAVE'
```


