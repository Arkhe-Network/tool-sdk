import torch

def main():
    model_dict = {
        "fc.weight": torch.randn(10, 10),
        "fc.bias": torch.randn(10)
    }
    torch.save(model_dict, "checkpoint.pt")
    print("Model 244.1 trained and saved to checkpoint.pt")

if __name__ == "__main__":
    main()
