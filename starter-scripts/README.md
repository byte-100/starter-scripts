# Starter Scripts
A collection of small Python scripts for practicing data work, automation, and interview prep inside an isolated virtual environment.

## Project Structure
- `scripts/` — Individual scripts to run in the .venv 
- `data/` — Sample input files (like CSV logs)
- `docs/` — Notes and reference terms (like `glossary.md`)
- `requirements.txt` — Python packages needed to run the scripts


## 01_Pandas_Summary.py - Built a Pandas aggregation script (pandas_summary.py) that groups event logs by contributor to calculate total hours, funds raised, and event counts, designed to transition from sample data to CSV exports.
## What I Learned
- **Where `.gitignore` goes matters:** If your `.venv` folder is at the top level of your repo, your `.gitignore` file needs to be there too. Otherwise, Git tries to track thousands of extra files.
- **Greyed-out files are a good sign:** Seeing `.venv` dimmed in VS Code just means Git is ignoring it like it should—Python can still use it normally.
- **Terminal vs. VS Code:** Just because VS Code shows a warning (like `reportMissingModuleSource` on `import pandas as pd`) doesn't always mean your code is broken. If it runs in your terminal with `.venv` active, you just need to tell VS Code to use that same `.venv` Python.
- **Installing packages safely:** Turn on your `.venv` first (`source .venv/bin/activate`) before running `pip install`, so packages stay inside your project instead of going to your global Mac Python.
- **Getting unstuck in the terminal:** Press `q` to exit Git viewers, to leave the Python prompt.

From the outer project root where `.venv` lives:

```bash
source .venv/bin/activate
python -m pip install -r starter-scripts/requirements.txt
python starter-scripts/scripts/01_pandas_summary.p
```

## 02_numpy_metric.py - Created a vectorized NumPy benchmarking script (numpy_metrics.py) to compute mean, standard deviation, and above-average threshold metrics for performance analysis.
## What I Learned 
- **NumPy arrays vs. Python lists:** `np.array(...)` lets you do math across a whole list of numbers at once instead of writing a `for` loop.
- **Quick stats built in:** `.mean()` gives the average and `.std()` gives the standard deviation (how spread out the scores are), so you don't have to calculate them by hand.
- **Filtering with one line (boolean indexing):** `scores[scores > scores.mean()]` checks every score against the average and keeps only the ones that are higher.
- **Clean output:** `:.2f` rounds numbers to 2 decimal places in f-strings, and `.tolist()` converts a NumPy array back into a normal Python list so it prints cleanly with commas.
- **Running inside `.venv`:** Since NumPy is already installed in `.venv` (alongside pandas), keeping `.venv` active lets you run the script right away with no extra setup.

## 03_sqlite_crud.py - Developed a SQLite CRUD utility (sqlite_crud.py) using parameterized SQL queries to create relational tables, manage task records, and retrieve filtered status reports.
## What I learned 
- **Built into Python:** `sqlite3` comes pre-installed with Python, so you don't need to install anything new inside `.venv` to create and query a local database.
- **Database file & cursor:** `sqlite3.connect("tracker.db")` creates a local database file if it doesn't exist yet, and `conn.cursor()` gives you the tool to run SQL commands on it.
- **Creating tables safely:** Using `CREATE TABLE IF NOT EXISTS` prevents errors if you run the script more than once.
- **Preventing SQL injection (`?` placeholders):** Passing values with `(?, ?)` instead of pasting strings directly into SQL keeps queries safe and avoids formatting bugs.
- **Saving and closing:** `conn.commit()` saves your changes (like `INSERT` and `UPDATE`) to the file, `fetchall()` grabs the matching rows as a Python list, and `conn.close()` closes the connection cleanly.

## 04_sklearn_classifier.py - Built an end-to-end Scikit-learn classification pipeline (sklearn_classifier.py) with reproducible train/test splitting and accuracy evaluation to model binary outcome predictions.
## What I learned
- **Features (`X`) vs. Labels (`y`):** `X` holds the input data (`study_hours`, `practice_problems`) and `y` holds the answers the model tries to predict (`1` = passed, `0` = needs review).
- **Splitting train and test data:** `train_test_split(...)` holds back 25% of the data (`test_size=0.25`) so you can test the model on examples it hasn't seen yet, and `random_state=42` keeps the split repeatable every time you run it.
- **Fit, then predict:** `model.fit(X_train, y_train)` trains the `LogisticRegression` model on the training data, and `model.predict(X_test)` makes predictions on the test data.
- **Checking accuracy:** `accuracy_score(y_test, preds)` compares the model's predictions to the real test answers to give a simple score between `0.0` and `1.0`.

### 05_pytorch_linear.py - Implemented a foundational PyTorch linear model (pytorch_linear_demo.py) demonstrating reproducible seeding, tensor shape validation, and forward-pass inference
## What I learned 
- **Repeatable random setup:** `torch.manual_seed(42)` fixes PyTorch's random numbers so you get the same fake input data and starting weights every time you run the script.
- **Batch shape:** `torch.randn(4, 3)` creates a 2D tensor with 4 rows (samples) and 3 columns (features), matching the shape `(4, 3)`.
- **Linear layer math:** `nn.Linear(3, 1)` takes 3 input features per row and outputs 1 number per row using learned weights plus a bias (`(4, 3)` in → `(4, 1)` out).
- **Detaching for printing:** `.detach()` returns a tensor view disconnected from the autograd computation graph, which is a clean habit when inspecting outputs outside training loops.

### 06_keras_model.py - Created a TensorFlow/Keras Sequential network (keras_model_demo.py) with ReLU and sigmoid layers to run probability-based inference on structured numeric inputs
## What I learned 
- **Explicit input shape:** `tf.keras.layers.Input(shape=(2,))` defines that each row has 2 features, letting Keras build the layer weights right away.
- **Stacking layers in order:** `tf.keras.Sequential([...])` passes data straight from one layer to the next—here, a hidden `Dense(8)` layer into a `Dense(1)` output layer.
- **Activation functions matter:** `"relu"` keeps positive signals and zeroes out negatives in the hidden layer, while `"sigmoid"` squashes the final output into a `0.0` to `1.0` probability.
- **Converting outputs to NumPy:** `.numpy()` turns the TensorFlow tensor returned by `model(x_sample)` into a standard NumPy array for clean printing.

## 07_hf_pipeline.py
### What I learned 

- **Pipeline:** A ready-made inference wrapper that handles text prep, model execution, and output formatting in one step.
- **Sentiment Analysis:** Classifying text polarity (such as positive or negative tone) along with a confidence score.
- **Batch Inference:** Scoring multiple inputs in a single call to amortize overhead.
- **Pre-trained Weights:** Saved parameters from prior training that let you run inference without training from scratch.
- **Model Revision (`revision`):** A specific commit hash (like `714eb0f`) that locks the exact snapshot of a model so updates cannot silently swap files.
- **`trust_remote_code=False`:** A safety flag that blocks custom Python code hosted inside a model repository from executing locally.
- **`.safetensors`:** A weight file format designed to store raw tensor data safely without running arbitrary code when loaded (safer than legacy pickle files).
- **Local Cache / `HF_HUB_OFFLINE=1`:** Models download once to local disk; setting `HF_HUB_OFFLINE=1` forces future runs to use cached files with no network requests.
- **`HF_TOKEN`:** An optional authentication token for higher download rate limits or gated models; not required for public models.

(Connected & Local)
- **Run command:**
```bash
1st (Original): Old unpinned file → python starter-scripts/scripts/07_hf_pipeline.py

2nd (Offline): Same command with the env flag to block network calls → HF_HUB_OFFLINE=1 python starter-scripts/scripts/07_hf_pipeline.py

3rd (New/Pinned): New file with model, revision="714eb0f", and trust_remote_code=False → python starter-scripts/scripts/07_hf_pipeline.py
```
![alt text](<github1.png>)
![alt text](github2.png)
![alt text](<github3.png>)
![alt text](<clear cache.png>)


### PriorityQueue.java - A standalone Java demo that models tasks with a numeric priority (`1` = highest) and drains them in priority order using `java.util.PriorityQueue`. Unlike a standard first-in, first-out queue, the lowest number always comes out first.

### What I learned 
- **Java doesn't use `.venv` or `pip`:** `.venv` and `pip` are only for Python libraries. Java compiles and runs on its own JDK/JVM toolchain using `javac` and `java`, completely separate from your Python environment.
- **Compiling to `/tmp/java-out` keeps Git clean:** Running `javac -d /tmp/java-out` puts compiled `.class` files in a temporary macOS folder outside your repo, so you don't accidentally commit build clutter. Not seeing `/tmp/java-out` in VS Code or GitHub Desktop is a good sign.
- **Class names can collide with imports:** Naming the file and class `PriorityQueue.java` caused an error because it clashed with `java.util.PriorityQueue`. Renaming it to `PriorityQueueDemo.java` fixed the collision and matched Java's filename rule.
- **How `PriorityQueue` orders tasks:** Java's `PriorityQueue` is a min-heap by default, so lower numbers come out first (`1` before `2` before `3`). Implementing `Comparable<Task>` and `compareTo()` tells Java to sort tasks by their `priority` number, and `poll()` removes them one by one until empty.
- **Python has priority queues too:** Using Java here wasn't because Python lacks the data structure (Python has `heapq` and `queue.PriorityQueue`)—it's to practice Java OOP and collections alongside the Python scripts.
- **Reading `git status` before committing:** Seeing `modified` or `untracked` files means changes are sitting in your working folder ready to be staged—either with `git add` in `bash` or by checking them off in GitHub Desktop.
A small Java file that stores tasks in a `java.util.PriorityQueue` and pulls them out by priority order instead of the order they were added. Lower priority numbers run first (`1` before `2` before `3`).

```bash
# 1. Verify JDK tools (no .venv or pip required)
javac -version && java -version
# 2. Create a scratch output folder and compile into it
mkdir -p /tmp/java-out
javac -d /tmp/java-out starter-scripts/scripts/PriorityQueueDemo.java
# 3. Run the compiled bytecode on the JVM
java -cp /tmp/java-out PriorityQueueDemo
```


