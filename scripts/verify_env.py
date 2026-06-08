"""Verify Mac environment for ECG project."""

import sys


def main() -> None:
    print(f"Python: {sys.version.split()[0]}")
    print(f"Platform: {sys.platform}")

    try:
        import torch

        print(f"PyTorch: {torch.__version__}")
        print(f"CUDA available: {torch.cuda.is_available()}")
        print(f"MPS available: {torch.backends.mps.is_available()}")

        if torch.backends.mps.is_available():
            x = torch.randn(4, 1, 100, device="mps")
            y = x.mean()
            print(f"MPS smoke test: OK (mean={y.item():.4f})")
        else:
            print("MPS not available — will use CPU")
    except ImportError:
        print("PyTorch NOT installed. Run: pip install -r requirements.txt")
        sys.exit(1)

    for pkg in ("numpy", "pandas", "wfdb", "yaml", "sklearn"):
        try:
            __import__(pkg if pkg != "yaml" else "yaml")
            print(f"{pkg}: OK")
        except ImportError:
            print(f"{pkg}: MISSING")

    print("\nNext: python train.py --dataset dummy --epochs 3")


if __name__ == "__main__":
    main()
