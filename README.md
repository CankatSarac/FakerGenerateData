# FakerGenerateData

Generate fictional datasets with Python and the [Faker](https://faker.readthedocs.io/) library for demonstration, testing and learning.

## Datasets

| Dataset | Generator notebook | Example CSV |
| --- | --- | --- |
| Employee records | [EmployeeFakerDataset.ipynb](EmployeeFakerDataset.ipynb) | [employee_records.csv](employee_records.csv) |
| Car park | [car-park-dataset-generator.ipynb](car-park-dataset-generator.ipynb) | [car_park.csv](car_park.csv) |
| Invoices | [invoices-dataset-generator.ipynb](invoices-dataset-generator.ipynb) | [invoices.csv](invoices.csv) |

## Quick start: inspect the data

Clone or download the repository and run the [CSV inspection script](inspect_dataset.py) with Python 3. It needs no additional packages:

```bash
python inspect_dataset.py employee_records.csv
python inspect_dataset.py car_park.csv --preview 3
python inspect_dataset.py invoices.csv
```

It reports the number of data rows, column names, and counts of blank cells as JSON. Add `--preview N` for the first N rows. The command is read-only; it does not modify the CSV files.

## Generate datasets

1. Clone the repository or download the notebook you want to run.

2. In a Python environment, install Faker and Jupyter:

   ```bash
   python -m pip install Faker jupyter
   ```

3. Start Jupyter Notebook from the repository directory:

   ```bash
   jupyter notebook
   ```

4. Open the relevant `.ipynb` notebook and run its cells in order. Alternatively, open the notebook in Google Colab. Check the notebook for its dataset size and any additional dependencies.

5. The repository includes example CSV files so you can explore the datasets without rerunning the generators. Regenerating a dataset may overwrite its existing CSV; keep a copy if needed.

## Note

These datasets are synthetic and intended for demonstration, testing and education only. Do not use them for real-world decisions or as evidence about actual people or organisations.
