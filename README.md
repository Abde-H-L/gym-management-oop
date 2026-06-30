# Gym Management System (Python OOP)

A console-based gym management system built in Python, practicing class hierarchies, inheritance, encapsulation and composition.

## What it does

Manages a gym's employees (coaches and instructors, both inheriting from a base `Empleados` class), members, facilities and activities. Coaches and instructors get assigned to activities, members can sign up for them, and monthly salaries/fees are calculated automatically based on hours worked or membership type.

## Design

- `Empleados` → base class for staff, holds the list of activities assigned to that employee and calculates `horasTrabajadas()` (hours worked)
- `Entrenador` / `Monitor` → inherit from `Empleados`, each calculates their own salary based on hours worked plus a specialty/activity-type bonus
- `Actividad` → holds its own lists of assigned coaches and signed-up members
- `Socio` → calculates membership fee based on plan and a senior discount
- `Instalacion` → gym facility info
- `Lista*` classes (`ListaEmpleados`, `ListaSocios`, `ListaActividades`, `ListaInstalaciones`) → manage their collections internally, exposing access through `getPos(i)` instead of returning the raw list
- `utils_v2.py` → input validation helpers (DNI, names, numbers, dates...) shared across other class projects

## How to run

```bash
python3 main.py
```

Console menu to register staff, members, facilities and activities, assign coaches and members to activities, and check salaries/fees.

## Notes

This was originally a graded exercise; this version has a few design fixes over the original submission (lists no longer exposed directly from list-holder classes, salary calculation tied to actual hours worked instead of a manual input, members/coaches properly tracked per activity).
