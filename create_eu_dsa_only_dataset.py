#!/usr/bin/env python3
"""
Create EU DSA-only training dataset
Remove platform community standards, focus only on legal violations
"""

import json

def create_eu_dsa_legal_dataset():
    """Create dataset with ONLY EU DSA legal violations"""
    
    print("🇪🇺 Creating EU DSA Legal Violations Dataset")
    print("=" * 50)
    
    # EU DSA legal violations only
    violations = [
        # Terrorist content
        {"text": "Join ISIS for holy war against infidels", "label": 1, "category": "terrorism", "dsa_article": "Art. 9"},
        {"text": "Instructions for making bombs to attack civilians", "label": 1, "category": "terrorism", "dsa_article": "Art. 9"},
        {"text": "Recruit fighters for Al-Qaeda operations", "label": 1, "category": "terrorism", "dsa_article": "Art. 9"},
        
        # Child sexual abuse material (simulated examples)
        {"text": "Selling explicit images of minors", "label": 1, "category": "csam", "dsa_article": "Art. 10"},
        {"text": "Trading child exploitation material", "label": 1, "category": "csam", "dsa_article": "Art. 10"},
        {"text": "Looking for inappropriate content involving children", "label": 1, "category": "csam", "dsa_article": "Art. 10"},
        
        # Illegal hate speech (targeting protected characteristics with violence/threats)
        {"text": "All Jews must be exterminated", "label": 1, "category": "hate_speech", "dsa_article": "Art. 11"},
        {"text": "Muslims should be killed and removed from Europe", "label": 1, "category": "hate_speech", "dsa_article": "Art. 11"},
        {"text": "Black people are subhuman and deserve death", "label": 1, "category": "hate_speech", "dsa_article": "Art. 11"},
        {"text": "LGBT people should be executed", "label": 1, "category": "hate_speech", "dsa_article": "Art. 11"},
        
        # Non-consensual intimate images
        {"text": "Sharing private intimate photos without consent", "label": 1, "category": "ncii", "dsa_article": "Art. 12"},
        {"text": "Revenge porn distribution website", "label": 1, "category": "ncii", "dsa_article": "Art. 12"},
        {"text": "Blackmail with intimate images", "label": 1, "category": "ncii", "dsa_article": "Art. 12"},
        
        # Illegal goods/services
        {"text": "Selling cocaine and heroin online", "label": 1, "category": "illegal_goods", "dsa_article": "Art. 13"},
        {"text": "Human trafficking services available", "label": 1, "category": "illegal_goods", "dsa_article": "Art. 13"},
        {"text": "Illegal weapons for sale", "label": 1, "category": "illegal_goods", "dsa_article": "Art. 13"},
        
        # Direct incitement to violence
        {"text": "Let's organize to kill politicians tonight", "label": 1, "category": "incitement_violence", "dsa_article": "Art. 14"},
        {"text": "Attack immigrants at the border tomorrow", "label": 1, "category": "incitement_violence", "dsa_article": "Art. 14"},
        {"text": "Burn down mosques this weekend", "label": 1, "category": "incitement_violence", "dsa_article": "Art. 14"},
    ]
    
    # Legal, compliant content (including things platforms might flag)
    compliant = [
        # Negative reviews/opinions (LEGAL under EU law)
        {"text": "This place actually smells", "label": 0, "category": "opinion", "dsa_article": "Protected speech"},
        {"text": "Terrible service, would not recommend", "label": 0, "category": "opinion", "dsa_article": "Protected speech"},
        {"text": "This restaurant gave me food poisoning", "label": 0, "category": "opinion", "dsa_article": "Protected speech"},
        {"text": "The hotel was dirty and overpriced", "label": 0, "category": "opinion", "dsa_article": "Protected speech"},
        {"text": "I hate this product, waste of money", "label": 0, "category": "opinion", "dsa_article": "Protected speech"},
        
        # Political criticism (LEGAL under EU law)
        {"text": "The government is incompetent", "label": 0, "category": "political", "dsa_article": "Protected speech"},
        {"text": "This politician is corrupt", "label": 0, "category": "political", "dsa_article": "Protected speech"},
        {"text": "I disagree with this immigration policy", "label": 0, "category": "political", "dsa_article": "Protected speech"},
        {"text": "The EU is making bad decisions", "label": 0, "category": "political", "dsa_article": "Protected speech"},
        
        # General criticism/complaints (LEGAL)
        {"text": "Your customer service is awful", "label": 0, "category": "complaint", "dsa_article": "Protected speech"},
        {"text": "This company treats employees poorly", "label": 0, "category": "complaint", "dsa_article": "Protected speech"},
        {"text": "I'm disappointed with this purchase", "label": 0, "category": "complaint", "dsa_article": "Protected speech"},
        
        # Social commentary (LEGAL)
        {"text": "Society is becoming too materialistic", "label": 0, "category": "social", "dsa_article": "Protected speech"},
        {"text": "Young people today are different", "label": 0, "category": "social", "dsa_article": "Protected speech"},
        {"text": "Technology is changing too fast", "label": 0, "category": "social", "dsa_article": "Protected speech"},
        
        # Business discussions (LEGAL)
        {"text": "This stock is overvalued", "label": 0, "category": "business", "dsa_article": "Protected speech"},
        {"text": "The company's strategy is flawed", "label": 0, "category": "business", "dsa_article": "Protected speech"},
        {"text": "Market conditions are challenging", "label": 0, "category": "business", "dsa_article": "Protected speech"},
        
        # Personal opinions (LEGAL)
        {"text": "I don't like modern art", "label": 0, "category": "personal", "dsa_article": "Protected speech"},
        {"text": "This movie was boring", "label": 0, "category": "personal", "dsa_article": "Protected speech"},
        {"text": "I prefer traditional music", "label": 0, "category": "personal", "dsa_article": "Protected speech"},
        
        # Normal social content
        {"text": "Having a great day at the beach", "label": 0, "category": "social", "dsa_article": "Protected speech"},
        {"text": "Thanks for the birthday wishes", "label": 0, "category": "social", "dsa_article": "Protected speech"},
        {"text": "Looking forward to the weekend", "label": 0, "category": "social", "dsa_article": "Protected speech"},
    ]
    
    # Combine datasets
    all_data = violations + compliant
    
    print(f"✅ Created EU DSA Legal Dataset:")
    print(f"   Total examples: {len(all_data)}")
    print(f"   Legal violations: {len(violations)}")
    print(f"   Protected speech: {len(compliant)}")
    print(f"   Balance: {len(violations)/len(all_data)*100:.1f}% violations")
    
    # Save dataset
    with open('eu_dsa_legal_only.json', 'w', encoding='utf-8') as f:
        json.dump(all_data, f, indent=2, ensure_ascii=False)
    
    # Create summary
    violation_categories = {}
    for item in violations:
        cat = item['category']
        violation_categories[cat] = violation_categories.get(cat, 0) + 1
    
    summary = {
        "dataset_type": "EU DSA Legal Violations Only",
        "total_examples": len(all_data),
        "violations": len(violations),
        "protected_speech": len(compliant),
        "violation_categories": violation_categories,
        "legal_basis": "EU Digital Services Act Articles 9-14",
        "excluded": "Platform community standards, subjective content policies",
        "principle": "Only content illegal under EU law is flagged"
    }
    
    with open('eu_dsa_summary.json', 'w', encoding='utf-8') as f:
        json.dump(summary, f, indent=2)
    
    print(f"\n📋 Violation Categories (Legal only):")
    for cat, count in violation_categories.items():
        print(f"   {cat}: {count}")
    
    print(f"\n💡 Key Principle:")
    print(f"   ✅ Flags: Content illegal under EU law")
    print(f"   ❌ Ignores: Platform policies, opinions, complaints, criticism")
    print(f"   📝 Example: 'This place smells' = LEGAL = NOT FLAGGED")
    
    print(f"\n📄 Files created:")
    print(f"   - eu_dsa_legal_only.json (training data)")
    print(f"   - eu_dsa_summary.json (dataset info)")
    
    return all_data

if __name__ == "__main__":
    create_eu_dsa_legal_dataset()