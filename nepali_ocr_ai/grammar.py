"""
Nepali Grammar & Varnavinyas Orthography Checker (नेपाल प्रज्ञा-प्रतिष्ठान नियम).
Implements INV-NEP-004.
"""

from typing import List, Dict, Any
import re

COMMON_VARNAVINYAS_RULES = [
    # (Regex pattern, Replacement, Category, Explanation)
    (r'गरि\s+सके\s*पछि', 'गरिसकेपछि', 'पदयोग', 'संयोजक र पूर्वकालिक क्रियालाई पदयोग गर्नुपर्छ ।'),
    (r'गर्नु\s+भयो', 'गर्नुभयो', 'पदयोग', 'आदरार्थी सहायक क्रिया पदयोग गर्नुपर्छ ।'),
    (r'जानु\s+भयो', 'जानुभयो', 'पदयोग', 'आदरार्थी सहायक क्रिया पदयोग गर्नुपर्छ ।'),
    (r'भएको\s+ले', 'भएकाले', 'विभक्ति पदयोग', 'नामयोगी तथा विभक्ति पदयोग गर्नुपर्छ ।'),
    (r'राम\s+ले', 'रामले', 'विभक्ति पदयोग', 'विभक्ति चिन्ह नामसँग जोडेर (पदयोग) लेख्नुपर्छ ।'),
    (r'शन्ति', 'शान्ति', 'ह्रस्व/दीर्घ', 'शान्ति शब्द दीर्घ हुनुपर्छ ।'),
    (r'सहि', 'सही', 'ह्रस्व/दीर्घ', 'सत्य वा हस्ताक्षर अर्थमा "सही" लेखिन्छ ।')
]


def check_nepali_grammar(text: str, strictness: str = "standard") -> Dict[str, Any]:
    """
    Performs deterministic and heuristic grammar/orthography linting on Nepali Devanagari text.
    """
    issues: List[Dict[str, str]] = []
    corrected = text
    
    for pattern, repl, cat, explanation in COMMON_VARNAVINYAS_RULES:
        matches = list(re.finditer(pattern, corrected))
        for m in matches:
            matched_text = m.group(0)
            issues.append({
                "original": matched_text,
                "replacement": repl,
                "category": cat,
                "explanation": explanation
            })
            corrected = re.sub(pattern, repl, corrected)
            
    return {
        "original_text": text,
        "corrected_text": corrected,
        "issue_count": len(issues),
        "issues_found": issues
    }
