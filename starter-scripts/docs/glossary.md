### Dictionary / Glossary Terms 

### Pandas Summary 01_pandas_summary.py
* **DataFrame:** A 2D labeled table (rows and columns), similar to a SQL table or spreadsheet sheet.
* **GroupBy (`groupby`):** A split-apply-combine operation that buckets rows sharing a key (here, `member`) before computing metrics.
* **Aggregation (`agg`):** Collapsing multiple rows in a group into single summary values (`sum`, `count`, `mean`).
* **`as_index=False`:** Keeps the grouping column (`member`) as a normal column instead of moving it into the row index, making exports and sorting cleaner.
* **Deterministic sorting (`sort_values`):** Orders output consistently; note that ties in `total_hours` keep their relative order unless you add a tie-breaker column.

## NumPy Terms (`02_numpy_metric.py`)
- **Array:** A NumPy list of numbers that lets you do math on all of them at the same time.
- **Mean:** The average.
- **Standard Deviation (Std Dev):** How spread out the numbers are from the average.
- **Boolean Indexing:** Filtering a list by keeping only the numbers that pass a rule (like "higher than the average").
- **`.tolist()`:** Turns a NumPy array back into a normal Python list so it prints neatly.

## SQLite Terms (`03_sqlite_crud.py`)
- **CRUD:** The four basic database actions: **C**reate, **R**ead, **U**pdate, and **D**elete.
- **Connection:** The open link between your Python script and your database file.
- **Cursor:** The tool Python uses to send SQL commands to the database.
- **Primary Key:** A unique ID number for each row so nothing gets mixed up.
- **`?` Placeholders:** Safe blank spots in a SQL command where Python fills in your values so it doesn't break or get hacked.
- **Commit:** Pressing "save" so your database changes stick.
- **`.fetchall()`:** Grabs all the matching rows from a search and puts them in a list.

## Scikit-Learn Terms (`04_sklearn_classifier.py`)
- **Features (`X`):** The clues or input info the model looks at (like study hours).
- **Target (`y`):** The right answer the model is trying to guess (like pass or fail).
- **Train/Test Split:** Splitting your data so the model learns from one part and gets quizzed on a different part.
- **`random_state`:** A number that makes the random split happen the exact same way every time.
- **Logistic Regression:** A simple model that learns to sort things into two groups (like `0` or `1`).
- **Fit:** The "studying" step where the model learns from the training data.
- **Predict:** The "guessing" step where the model tries to answer new questions.
- **Accuracy Score:** What percent of guesses the model got right (from `0.0` to `1.0`).

## Pytorch_linear Terms ('05_pytorch_linear.py')
- **Tensor:** PyTorch's version of a NumPy array that can also track gradients and run on GPUs.
- **Seed (`torch.manual_seed`):** A starting number that makes "random" tensors and weights repeatable across runs.
- **Batch:** A small group of examples processed together in one pass (here, 4 samples at a time).
- **Shape (`.shape`):** The dimensions of a tensor—for example, `(4, 3)` means 4 rows and 3 columns.
- **Linear Layer (`nn.Linear`):** A basic neural network layer that multiplies inputs by weights and adds a bias (`in_features` → `out_features`).
- **`.detach()`:** Detaches a tensor from gradient tracking so you can safely inspect or convert values without tying them to backpropagation.

## Keras_Model Terms (`06_keras_model.py`)
- **Sequential Model:** A stack of layers where data flows straight through in one line from first to last.
- **Input Layer (`Input`):** Declares the expected shape of a single data sample (here, 2 features).
- **Dense Layer:** A standard fully connected layer where every neuron connects to every input from the previous layer.
- **ReLU (`"relu"`):** An activation function that outputs `0` for negative values and keeps positive values as-is.
- **Sigmoid (`"sigmoid"`):** An activation function that squashes numbers into a `0` to `1` range, commonly used for yes/no probabilities.
- **`.numpy()`:** Converts a TensorFlow tensor into a regular NumPy array.

### `hf_pipeline_demo.py` — Hugging Face Sentiment Pipeline
- **High-level task wrapper:** `pipeline("sentiment-analysis")` bundles tokenization, a pre-trained model, and post-processing into one callable object.
- **Batch inference:** Passing a list of strings returns one dictionary per input, keeping output order aligned with the source texts.
- **Readable output loop:** Iterating with `for item in results:` prints each label and confidence score cleanly without extra formatting code.
- **First-run download behavior:** The initial execution pulls weights locally, so subsequent runs finish faster once cached.

