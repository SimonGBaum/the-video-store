# Code Platoon Video

A command-line video rental store built with object-oriented Python.

---

## What It Is

Code Platoon Video is a small inventory and rental system for a video store. It manages a catalog of videos and a list of customers, and it enforces rental rules based on each customer's account type.

The project was built to practice core object-oriented design in Python:

- encapsulation with validating properties
- inheritance and polymorphism through customer account subclasses
- class methods used as factories
- reading and writing CSV files

It began as a Code Platoon assessment and was finished and refactored afterward. The original assignment brief is kept in [`docs/ASSIGNMENT.md`](docs/ASSIGNMENT.md).

---

## What It Does

| Menu option | What happens |
| --- | --- |
| 1. View Inventory | Lists every video with its release year, rating and copies available |
| 2. View Customers | Lists every customer with their id, account type, name and current rentals |
| 3. New Customer | Creates a customer with an auto-generated id and no rentals |
| 4. Rent a Video | Rents a video to a customer if a copy is in stock and their account allows it |
| 5. Return a Video | Returns a video the customer currently has |
| 6. Exit | Prints a goodbye message; all changes are saved to disk |

**Rental rules by account type**

| Code | Account | Max rentals at once | Can rent R-rated |
| --- | --- | --- | --- |
| `sx` | Standard | 1 | Yes |
| `px` | Premium | 3 | Yes |
| `sf` | Standard Family | 1 | No |
| `pf` | Premium Family | 3 | No |

**Other behavior**

- **Saved between runs.** Customers, rentals and stock counts are written to `data/save/` on exit and loaded again on the next start.
- **Input validation.** Invalid account types are asked for again. A customer id that isn't a number, or a title that isn't found, gives a "not found" message. Returning a video the customer doesn't have is refused. None of these crash the app.
- **Case-insensitive titles.** `up`, `UP` and `Up` all find the same video.

---

## How to Run It

**1. Prerequisites:** Python 3.11 or newer, and `pip`.

**2. Clone the repository and move into it**

```bash
git clone https://github.com/SimonGBaum/the-video-store.git
cd the-video-store
```

**3. Install dependencies.** The only dependency is pytest, which is used for the tests.

```bash
pip install -r requirements.txt
```

**4. Start the app from the project root.** The data file paths are relative, so the app has to be started from the project root.

```bash
python3 main.py
```

**5. Use the menu.** Type a number and press Enter. The menu comes back after every action until you choose `6`.

```
Welcome to Code Platoon Video!
Please select an option:
1. View Inventory
2. View Customers
3. New Customer
4. Rent a Video
5. Return a Video
6. Exit
4
What is the customer's id?
4
What is the title of the video?
up
Success! Ross rented Up.
```

**6. Reset the store data (optional).** Delete the save folder. The next run starts again from the original data.

```bash
rm -rf data/save
```

---

## Running the Tests

| How | Command |
| --- | --- |
| All tests | `pytest tests` or `./run_all_tests.sh` |
| One test file | `./run_a_test.sh test_24_store_load_data.py` (include `.py`) |
| One test, verbose | `pytest tests/test_24_store_load_data.py -v` |
| In Docker | `./run_docker.sh` (builds the image, then runs `pytest tests` in a container) |
| On GitHub | Runs automatically through `.github/workflows/tests.yml` on every push and on pull requests into `main` |

---

## Technologies Used

| Technology | Where it's used |
| --- | --- |
| Python 3 | All application code (`main.py`, `classes/`) |
| `csv` (standard library) | Reading and writing customer and video data (`Store.load_data`, `Store.save_data`) |
| `os`, `shutil` (standard library) | Creating `data/save/` and copying the seed files on the first run (`main.py`) |
| CSV files | Data storage (`data/customers.csv`, `data/videos.csv`, `data/save/`) |
| pytest | The 25-test suite (`tests/`), pinned in `requirements.txt` |
| pytest `monkeypatch` | Fakes keyboard input to test the interactive methods |
| Docker | `Dockerfile` (`python:3.11-slim`) runs the test suite in a container |
| GitHub Actions | `.github/workflows/tests.yml` (`actions/checkout@v7`, `actions/setup-python@v7`, Python 3.11) |
| Bash | Helper scripts `run_all_tests.sh`, `run_a_test.sh`, `run_docker.sh` |
| Git / GitHub | Version control and hosting |

---

## Project Structure

```
.
├── main.py                       # Entry point: sets up save files, starts the store, saves on exit
├── classes/
│   ├── __init__.py               # Marks classes/ as a package
│   ├── videos.py                 # Video model
│   ├── customers.py              # Customer base model
│   ├── customer_types.py         # Customer_px, Customer_pf, Customer_sx, Customer_sf subclasses
│   └── store.py                  # Store: data loading/saving, menu loop, rent/return logic
├── data/
│   ├── customers.csv             # Seed customer data (6 customers), never modified by the app
│   ├── videos.csv                # Seed video data (10 videos), never modified by the app
│   └── save/                     # Created at runtime; working copies the app reads and writes (gitignored)
├── tests/
│   ├── __init__.py
│   └── test_01 … test_25         # 25 pytest files (see Testing)
├── docs/
│   └── ASSIGNMENT.md             # Original Code Platoon assignment brief
├── .github/workflows/tests.yml   # CI: runs pytest on push and pull request
├── Dockerfile                    # Python 3.11 image that runs the test suite
├── requirements.txt              # Pinned pytest and its dependencies
├── run_all_tests.sh              # pytest tests
├── run_a_test.sh                 # Runs one test file by name
├── run_docker.sh                 # Builds and runs the Docker test image
├── __init__.py                   # Marks the project root as a package
└── .gitignore                    # Ignores caches, .pyc files and data/save/
```

---

## How the Code Is Organized

```
main.py
  │  creates
  ▼
Store  ── load_data() / save_data() ──►  CSV files (data/save/*.csv)
  │
  ├── customers: dict[int, Customer]
  │                 ▲
  │                 │ inherits
  │      Customer_px · Customer_pf · Customer_sx · Customer_sf
  │
  └── inventory: dict[str, Video]
```

| Class | File | Responsibility |
| --- | --- | --- |
| `Video` | `classes/videos.py` | One title in the catalog: title, rating, release year and copies available. Owns stock changes. |
| `Customer` | `classes/customers.py` | One customer: id, account type, name and current rentals. Owns adding and removing rentals, and gives out ids. |
| `Customer_px`, `Customer_pf`, `Customer_sx`, `Customer_sf` | `classes/customer_types.py` | One subclass per account type. Each sets its own `max_rent` and, where needed, overrides `can_rent()`. |
| `Store` | `classes/store.py` | Holds all customers and videos, loads and saves the CSV files, runs the menu loop, and coordinates rentals and returns. |

**Where the OOP concepts appear**

| Concept | Where in the code |
| --- | --- |
| Encapsulation | Every attribute is stored privately (`_title`, `_id`, …) and accessed through an `@property`. The setters validate input, for example a non-empty title, `release_year >= 0`, letters-only names, and a known account type. |
| Normalization in setters | `Video.title` applies `.title()` and `Video.rating` applies `.upper()`, so data is consistent no matter how it was typed. |
| Inheritance | The four account classes extend `Customer` and reuse all of its properties and methods. |
| Polymorphism | `Store.rent_video()` calls `customer.can_rent(video)` without knowing the account type. `Customer_pf` and `Customer_sf` override it to block R-rated titles. `Customer_px` overrides it to check its account type and the 3-rental limit. `Customer_sx` uses the base rule. |
| Class methods as factories | `Video.create_video(row)` and `Customer.create_customer(row)` build objects from CSV rows, converting the strings to the right types. |
| Shared class state | `Customer.last_id` is one counter shared by every customer class. `Customer.generate_id()` increments it and returns the new id. |
| Dict mapping codes to classes | `Store.customer_types` maps `'px'`/`'pf'`/`'sx'`/`'sf'` to their classes, so the right subclass is created from a code without `if/elif` chains. |

---

## Code Walkthrough

### Startup flow (`main.py`)

1. Creates `data/save/` if it doesn't exist.
2. On the first run, copies `data/customers.csv` and `data/videos.csv` into `data/save/`.
3. Creates `Store("Code Platoon Video", <save customers path>, <save videos path>)`. The constructor calls `load_data()` twice to build `customers` and `inventory`.
4. Calls `run_store()`, which loops on the menu until option 6 returns the goodbye message, and prints that message.
5. Calls `save_data()` in a `finally` block, so data is saved on a normal exit and on Ctrl+C.

### Menu options and the methods they call

`Store.run_store()` reads the user's choice and calls the matching method. Any other input prints `Invalid option. Please try again.`

| Option | Method | Prompts for | CRUD | What changes |
| --- | --- | --- | --- | --- |
| 1 | `view_inventory()` | — | Read | Nothing; prints each `Video` |
| 2 | `view_customers()` | — | Read | Nothing; prints each `Customer` |
| 3 | `new_customer()` | first name, last name, account type | Create | Adds a new customer to `Store.customers` |
| 4 | `rent_video()` | customer id, title | Update | Adds the title to the customer's rentals; decrements the video's copies |
| 5 | `return_video()` | customer id, title | Update | Removes the title from the customer's rentals; increments the video's copies |
| 6 | (in `run_store()`) | — | — | Returns `Thank you for visiting Code Platoon Video! Goodbye!`; `main.py` then saves |

### CRUD and data storage

All live data is held in two dictionaries on the `Store`. They're filled from CSV when the app starts and written back to CSV when it exits.

| Operation | Method(s) | File | How it works |
| --- | --- | --- | --- |
| **Create** | `Store.new_customer()` | `store.py` | Prompts for details, gets an id from `Customer.generate_id()`, looks up the subclass in `customer_types`, and inserts the new object into `customers[id]` |
| **Read** (from disk) | `Store.load_data(path, type)` | `store.py` | `csv.DictReader` turns each row into a dict. `Video.create_video()` or `Customer.create_customer()` builds the object, which is stored in a dict keyed by title or id. |
| **Read** (in memory) | `view_inventory()`, `view_customers()`, `get_customer_by_id()`, `get_video_by_title()` | `store.py` | Loop over the dicts, or look up by key with `dict.get()`, which returns `None` when not found |
| **Update** | `Customer.add_rental(video)` + `Video.decrease_copies()` | `customers.py`, `videos.py` | Appends the title to the rental list, then lowers the stock (raises `ValueError` at 0) |
| **Update** | `Customer.return_rental(video)` + `Video.increase_copies()` | `customers.py`, `videos.py` | Removes the title from the rental list, then raises the stock |
| **Save** | `Store.save_data()` | `store.py` | `csv.writer` overwrites both save files. Rental lists are joined with `/`. |

**CSV layouts**

| File | Columns | Example row |
| --- | --- | --- |
| `customers.csv` | `id, account_type, first_name, last_name, current_video_rentals` | `2,px,Chandler,Bing,The Dark Knight/Inception/The Prestige` |
| `videos.csv` | `title, rating, release_year, copies_available` | `Inception,PG-13,2010,4` |

**Why there are separate seed and save files.** The tests construct `Store("Test Store")`, which uses the default paths and so reads the original `data/*.csv` files. Those files have known contents (6 customers, 10 videos). Only `main.py` passes the `data/save/` paths. Running the app therefore never changes the data the tests depend on.

### Class reference

**`Video`** (`classes/videos.py`)

| Member | Kind | What it does |
| --- | --- | --- |
| `title` | property | Must be a non-empty string; stored title-cased |
| `rating` | property | Must be a non-empty string; stored uppercase |
| `release_year` | property | Must be an int ≥ 0 |
| `copies_available` | property | Must be an int ≥ 0 |
| `decrease_copies()` | method | Lowers copies by 1; raises `ValueError` if already 0 |
| `increase_copies()` | method | Raises copies by 1 |
| `__str__()` | method | `Inception (2010) - PG-13 - 4 copies available.` |
| `create_video(dict)` | classmethod | Builds a `Video` from a CSV row, converting year and copies to `int` |

**`Customer`** (`classes/customers.py`)

| Member | Kind | What it does |
| --- | --- | --- |
| `last_id` | class attribute | Shared id counter, starts at 0 |
| `ACCOUNT_TYPES` | class attribute | `('sx', 'px', 'sf', 'pf')` |
| `max_rent` | class attribute | Default rental limit of 1 |
| `id` | property | Must be an int ≥ 0 |
| `account_type` | property | Must be one of `ACCOUNT_TYPES` |
| `first_name`, `last_name` | property | Must be letters only (`str.isalpha()`) |
| `current_video_rentals` | property | A list of titles; anything that isn't a list becomes `[]` |
| `view_rentals()` | method | Returns the rental list |
| `can_rent(video)` | method | Base rule: `True` if the number of rentals is below `max_rent` |
| `add_rental(video)` | method | Appends the title and calls `video.decrease_copies()` |
| `return_rental(video)` | method | Removes the title and calls `video.increase_copies()` |
| `__str__()` | method | `2, px, Chandler, Bing, ['The Dark Knight', 'Inception', 'The Prestige']` |
| `generate_id()` | classmethod | Increments `Customer.last_id` and returns it |
| `create_customer(dict)` | classmethod | Builds a customer from a CSV row: assigns a new id, splits rentals on `/`, title-cases each title |

**Account subclasses** (`classes/customer_types.py`)

| Class | `max_rent` | `can_rent(video)` |
| --- | --- | --- |
| `Customer_sx` | 1 | Inherited base rule |
| `Customer_px` | 3 | `account_type == 'px'` and under the limit |
| `Customer_sf` | 1 | `False` for rating `R`; otherwise under the limit |
| `Customer_pf` | 3 | `False` for rating `R`; otherwise under the limit |

**`Store`** (`classes/store.py`)

| Member | Kind | What it does |
| --- | --- | --- |
| `name` | attribute | Store name used in the goodbye message |
| `customers_path`, `videos_path` | attribute | CSV paths to load from and save to (default to `./data/*.csv`) |
| `customer_types` | attribute | Maps account codes to customer classes |
| `customers` | attribute | `dict[int, Customer]` |
| `inventory` | attribute | `dict[str, Video]`, keyed by title-cased title |
| `menu` | attribute | Menu text shown on each loop |
| `load_data(path, type)` | method | Reads a CSV into a dict of objects |
| `save_data()` | method | Writes both dicts back to their CSV paths |
| `view_inventory()`, `view_customers()` | method | Print every video or customer |
| `new_customer()` | method | Prompts for details and creates a customer; returns it |
| `get_customer_by_id()` | method | Prompts for an id; returns the customer, or `None` |
| `get_video_by_title()` | method | Prompts for a title; returns the video, or `None` |
| `rent_video()` | method | Validates the request and performs a rental |
| `return_video()` | method | Validates the request and performs a return |
| `run_store()` | method | Menu loop; returns the goodbye string on option 6 |

### Walking through one action: Rent a Video

1. `run_store()` receives `4` and calls `rent_video()`.
2. `get_customer_by_id()` reads the id. If it isn't all digits, it returns `None`. Otherwise it converts the id to `int` and looks it up in `customers`.
3. `get_video_by_title()` reads the title, applies `.title()`, and looks it up in `inventory`.
4. If either lookup returned `None`, the app prints `Customer or video not found.` and goes back to the menu.
5. It checks `video.copies_available > 0` and `customer.can_rent(video)`. The second check runs the subclass's version of `can_rent`.
6. If both checks pass, `customer.add_rental(video)` adds the title and calls `video.decrease_copies()`. The app prints `Success! <name> rented <title>.`
7. Otherwise it prints `<name> cannot rent <title> right now.`

### Validation and error handling

| Check | Where | Result |
| --- | --- | --- |
| Property setters | `Video`, `Customer` | Raise `ValueError` on invalid data (empty title, negative year or copies, non-letter names, unknown account type) |
| Unknown account type | `Store.new_customer()` | Asks again until `sx`, `px`, `sf` or `pf` is entered |
| Customer id that isn't a number | `Store.get_customer_by_id()` | Returns `None`, which shows "Customer or video not found." |
| Unknown id or title | `rent_video()`, `return_video()` | "Customer or video not found." |
| Out of stock or account limit | `rent_video()` | "`<name>` cannot rent `<title>` right now." |
| Returning a video not rented | `return_video()` | "`<name>` does not have `<title>` rented." |
| Title casing | `Video.title`, `get_video_by_title()`, `create_customer()` | Titles are title-cased everywhere, so lookups and rental lists always match |
| Invalid menu choice | `run_store()` | "Invalid option. Please try again." |

---

## Testing

The suite contains 25 pytest files in `tests/`, one test each.

| Tests | Area | What they check |
| --- | --- | --- |
| 01–03 | `Video` structure | Private attributes, properties and methods exist |
| 04–07 | `Video` behavior | Decreasing copies, the error at 0, increasing copies, `create_video` |
| 08–10 | `Customer` structure | Private attributes, properties and methods exist |
| 11–15 | `Customer` behavior | `view_rentals`, `add_rental`, `return_rental`, `generate_id`, `create_customer` |
| 16–19 | Account rules | `px` can rent; `pf` blocks R; `sx` limit of 1; `sf` limit and R block |
| 20–24 | `Store` | Attributes, `new_customer`, `get_customer_by_id`, `get_video_by_title`, `load_data` (10 videos, 6 customers) |
| 25 | Full menu loop | Drives `run_store()` through an invalid option, viewing, creating, renting, returning and exit |

**Techniques used**

- `monkeypatch.setattr("builtins.input", ...)` feeds scripted answers to the methods that call `input()`.
- Tests that depend on ids set `Customer.last_id = 0` first, because the counter is shared class state.
- Tests read the seed CSVs in `data/`, never `data/save/`, so results are always the same.

---

## Known Limitations

- **Ids are regenerated on load.** `create_customer()` assigns ids from `Customer.last_id` and ignores the `id` column in the CSV. Ids stay stable only because rows are saved and loaded in the same order.
- **Saving happens only on exit.** Data is written when the app exits through option 6 or Ctrl+C. A forced kill of the process loses that session's changes.
- **Names must be letters only.** A name with a space, hyphen or apostrophe, such as `Mary Ann` or `O'Brien`, fails the `isalpha()` check in the setter and raises a `ValueError`.
- **There is no delete operation.** Customers and videos can't be removed from inside the app.
