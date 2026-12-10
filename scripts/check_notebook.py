"""Execute the notebook without modifying the canonical file."""
from pathlib import Path
import nbformat
from nbclient import NotebookClient
root=Path(__file__).resolve().parents[1]
nb=nbformat.read(root/"notebooks/reproduce.ipynb",as_version=4)
nbformat.validate(nb)
NotebookClient(nb,timeout=180,kernel_name="python3",resources={"metadata":{"path":str(root)}}).execute()
print("Notebook executed successfully.")
