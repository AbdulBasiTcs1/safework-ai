# Notebooks

`train_safework_colab.ipynb` is the Phase 3 training notebook. Open it in
Google Colab, select a T4 GPU runtime, and run every cell. It clones this
repository, downloads the dataset, builds the leakage-free grouped split,
fine-tunes pretrained YOLO11s for 60 epochs, evaluates on the untouched test
split, and downloads `safework-results.zip` with the trained weights, curves
and confusion matrix.

Open in Colab:
https://colab.research.google.com/github/AbdulBasiTcs1/safework-ai/blob/main/notebooks/train_safework_colab.ipynb
