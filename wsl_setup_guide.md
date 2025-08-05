# WSL Setup Guide for EU DSA Model Training

## Step 1: Install WSL2
```powershell
# Run in PowerShell as Administrator
wsl --install -d Ubuntu
# Restart computer when prompted
```

## Step 2: Initial WSL Setup
```bash
# After restart, open Ubuntu from Start menu
# Create username/password when prompted
sudo apt update && sudo apt upgrade -y
```

## Step 3: Install Python Dependencies
```bash
# Install Python and pip
sudo apt install python3-pip python3-venv -y

# Install ML libraries
pip3 install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cpu
pip3 install transformers scikit-learn numpy pandas

# Verify installation
python3 -c "import torch; print(f'PyTorch: {torch.__version__}')"
```

## Step 4: Transfer Training Files
```bash
# Create working directory
mkdir ~/eu-compliance
cd ~/eu-compliance

# Copy files from Windows to WSL
# From Windows, copy these files to: \\wsl$\Ubuntu\home\[username]\eu-compliance\
# - create_eu_dsa_only_dataset.py
# - retrain_eu_dsa_only.py
```

## Step 5: Run Training
```bash
cd ~/eu-compliance

# Create dataset
python3 create_eu_dsa_only_dataset.py

# Train model (will take 5-15 minutes)
python3 retrain_eu_dsa_only.py

# Verify output
ls -la compliance_model_eu_dsa_only/
```

## Step 6: Transfer to EC2
```bash
# Copy your EC2 key to WSL first
cp /mnt/c/path/to/Apriltwentwothree.pem ~/
chmod 600 ~/Apriltwentwothree.pem

# Transfer trained model
scp -r compliance_model_eu_dsa_only/ admin@54.237.63.119:/opt/eu-compliance/
```

## GPU Acceleration (Optional)
If you have NVIDIA GPU:
```bash
# Install CUDA support
pip3 install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118
```