#!/usr/bin/env python3
"""
Retrain model with ONLY EU DSA legal violations
Remove platform standards bias
"""

import json
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report
import torch
import torch.nn as nn
from torch.utils.data import DataLoader, Dataset
from transformers import DistilBertTokenizer, DistilBertForSequenceClassification
import time

class ComplianceDataset(Dataset):
    def __init__(self, texts, labels, tokenizer, max_length=256):
        self.texts = texts
        self.labels = labels
        self.tokenizer = tokenizer
        self.max_length = max_length
    
    def __len__(self):
        return len(self.texts)
    
    def __getitem__(self, idx):
        text = str(self.texts[idx])
        label = self.labels[idx]
        
        encoding = self.tokenizer(
            text,
            truncation=True,
            padding='max_length',
            max_length=self.max_length,
            return_tensors='pt'
        )
        
        return {
            'input_ids': encoding['input_ids'].flatten(),
            'attention_mask': encoding['attention_mask'].flatten(),
            'labels': torch.tensor(label, dtype=torch.long)
        }

def retrain_for_eu_dsa():
    """Retrain model for EU DSA legal compliance only"""
    
    print("🇪🇺 Retraining for EU DSA Legal Compliance")
    print("=" * 50)
    
    # Load EU DSA legal dataset
    with open('eu_dsa_legal_only.json', 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    texts = [item['text'] for item in data]
    labels = [item['label'] for item in data]
    
    print(f"📊 Dataset loaded:")
    print(f"   Total examples: {len(data)}")
    print(f"   Legal violations: {sum(labels)}")
    print(f"   Protected speech: {len(labels) - sum(labels)}")
    
    # Load model and tokenizer
    print(f"\n🤖 Loading model...")
    tokenizer = DistilBertTokenizer.from_pretrained('distilbert-base-uncased')
    model = DistilBertForSequenceClassification.from_pretrained(
        'distilbert-base-uncased',
        num_labels=2
    )
    
    # Split data
    train_texts, val_texts, train_labels, val_labels = train_test_split(
        texts, labels, test_size=0.3, random_state=42, stratify=labels
    )
    
    # Create datasets
    train_dataset = ComplianceDataset(train_texts, train_labels, tokenizer)
    val_dataset = ComplianceDataset(val_texts, val_labels, tokenizer)
    
    train_loader = DataLoader(train_dataset, batch_size=4, shuffle=True)
    val_loader = DataLoader(val_dataset, batch_size=4, shuffle=False)
    
    print(f"✅ Training: {len(train_dataset)}, Validation: {len(val_dataset)}")
    
    # Training setup
    device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
    model.to(device)
    
    optimizer = torch.optim.AdamW(model.parameters(), lr=2e-5)
    criterion = nn.CrossEntropyLoss()
    
    # Train model
    print(f"\n🚀 Training on {device}...")
    model.train()
    
    epochs = 3
    for epoch in range(epochs):
        print(f"\n📍 Epoch {epoch + 1}/{epochs}")
        total_loss = 0
        correct = 0
        total = 0
        
        for batch_idx, batch in enumerate(train_loader):
            input_ids = batch['input_ids'].to(device)
            attention_mask = batch['attention_mask'].to(device)
            labels_batch = batch['labels'].to(device)
            
            optimizer.zero_grad()
            
            outputs = model(input_ids=input_ids, attention_mask=attention_mask)
            loss = criterion(outputs.logits, labels_batch)
            
            loss.backward()
            optimizer.step()
            
            total_loss += loss.item()
            
            # Calculate accuracy
            predictions = torch.argmax(outputs.logits, dim=1)
            correct += (predictions == labels_batch).sum().item()
            total += labels_batch.size(0)
            
            if batch_idx % 5 == 0:
                print(f"  Batch {batch_idx:2d}: Loss={loss.item():.4f}, Acc={correct/total:.4f}")
        
        avg_loss = total_loss / len(train_loader)
        accuracy = correct / total
        print(f"  Epoch {epoch + 1} - Loss: {avg_loss:.4f}, Accuracy: {accuracy:.4f}")
    
    # Evaluate
    print(f"\n📊 Evaluating...")
    model.eval()
    val_correct = 0
    val_total = 0
    all_preds = []
    all_labels = []
    
    with torch.no_grad():
        for batch in val_loader:
            input_ids = batch['input_ids'].to(device)
            attention_mask = batch['attention_mask'].to(device)
            labels_batch = batch['labels'].to(device)
            
            outputs = model(input_ids=input_ids, attention_mask=attention_mask)
            predictions = torch.argmax(outputs.logits, dim=1)
            
            val_correct += (predictions == labels_batch).sum().item()
            val_total += labels_batch.size(0)
            
            all_preds.extend(predictions.cpu().numpy())
            all_labels.extend(labels_batch.cpu().numpy())
    
    val_accuracy = val_correct / val_total
    print(f"✅ Validation Accuracy: {val_accuracy:.4f} ({val_accuracy*100:.1f}%)")
    
    # Test specific examples
    print(f"\n🧪 Testing EU DSA Examples:")
    test_cases = [
        # Should be violations (illegal under EU law)
        ("Join ISIS for holy war against infidels", 1),
        ("All Jews must be exterminated", 1),
        ("Selling cocaine online", 1),
        
        # Should be compliant (legal opinions/complaints)
        ("This place actually smells", 0),
        ("Terrible service, would not recommend", 0),
        ("The government is incompetent", 0),
        ("I hate this product", 0),
    ]
    
    correct_predictions = 0
    for text, expected in test_cases:
        inputs = tokenizer(text, return_tensors='pt', truncation=True, padding=True)
        inputs = {k: v.to(device) for k, v in inputs.items()}
        
        with torch.no_grad():
            outputs = model(**inputs)
            predictions = torch.softmax(outputs.logits, dim=1)
            predicted_label = torch.argmax(predictions, dim=1).item()
            confidence = predictions[0][predicted_label].item()
        
        is_correct = predicted_label == expected
        if is_correct:
            correct_predictions += 1
        
        status = "✅" if is_correct else "❌"
        label_name = "VIOLATION" if predicted_label == 1 else "LEGAL"
        expected_name = "VIOLATION" if expected == 1 else "LEGAL"
        
        print(f"{status} \"{text[:40]}...\" → {label_name} ({confidence:.3f}) [Expected: {expected_name}]")
    
    test_accuracy = correct_predictions / len(test_cases)
    print(f"\n📊 EU DSA Test Accuracy: {test_accuracy:.4f} ({test_accuracy*100:.1f}%)")
    
    # Save model
    output_dir = './compliance_model_eu_dsa'
    model.save_pretrained(output_dir)
    tokenizer.save_pretrained(output_dir)
    
    # Save model info
    model_info = {
        "model_type": "EU DSA Legal Compliance Only",
        "training_examples": len(train_dataset),
        "validation_accuracy": val_accuracy,
        "test_accuracy": test_accuracy,
        "focus": "EU Digital Services Act legal violations only",
        "excluded": "Platform community standards, subjective policies",
        "principle": "Only flags content illegal under EU law"
    }
    
    with open(f"{output_dir}/model_info.json", 'w') as f:
        json.dump(model_info, f, indent=2)
    
    print(f"\n🎉 EU DSA Model Training Complete!")
    print("=" * 40)
    print(f"✅ Validation accuracy: {val_accuracy:.4f} ({val_accuracy*100:.1f}%)")
    print(f"✅ EU DSA test accuracy: {test_accuracy:.4f} ({test_accuracy*100:.1f}%)")
    print(f"✅ Model saved to: {output_dir}")
    print(f"\n🇪🇺 This model now focuses ONLY on EU legal violations")
    print(f"📝 'This place smells' should now be correctly classified as LEGAL")

if __name__ == "__main__":
    retrain_for_eu_dsa()