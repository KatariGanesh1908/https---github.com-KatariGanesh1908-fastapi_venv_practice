# FastAPI Calculator - Project Results

This folder contains example output files and test execution results for the
FastAPI Calculator project.

## Folder contents

- `api-outputs/` - JSON examples for calculator API responses and the
  standalone discount-calculator function.
- `pytest-results.txt` - Summary of the actual Pytest run shared for this
  project (42 passed, 1 warning).
- `screenshots/` - Place to add genuine screenshots captured from the running
  application and terminal.

## Example calculations

| Operation | Input | Expected result |
|---|---|---:|
| Addition | 10 + 20 | 30 |
| Subtraction | 10 - 5 | 5 |
| Multiplication | 10 x 5 | 50 |
| Division | 10 / 2 | 5 |
| Discount | Price 100, discount 20% | Final price 80 |

## Important

The JSON files are illustrative saved response examples based on the
project's tested behavior. They are not captured automatically from a live
server. The Pytest summary reflects the terminal output supplied for this
project.

No screenshots have been fabricated. Run the application and capture your
own browser/API and terminal screenshots, then save them in `screenshots/`.

Suggested screenshots:
1. FastAPI application or Swagger UI (`/docs`) running.
2. Addition response.
3. Subtraction response.
4. Multiplication response.
5. Division response.
6. Division-by-zero error response.
7. Discount calculator test or Python output.
8. Pytest terminal showing all 42 tests passed.

## How to add this folder to the project

Extract `calculator-project-results.zip` and copy the
`project-results` folder into the root of your repository.

Then run:

```powershell
git add project-results/
git commit -m "Add calculator project outputs and test results"
git push origin main
```
