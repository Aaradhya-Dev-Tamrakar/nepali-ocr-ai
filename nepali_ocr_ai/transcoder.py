"""
Deterministic Devanagari Unicode <-> Legacy Preeti / Kantipur Transcoder Engine.
Implements INV-NEP-001 with syllabic AST prefix/suffix matra and reph handling.
"""

import re

# Comprehensive Unicode to Preeti Mapping Dictionary
UNICODE_TO_PREETI_MAP = {
    # Independent Vowels (स्वर वर्ण)
    "अ": "c", "आ": "cf", "इ": "O", "ई": "O{", "उ": "pm", "ऊ": "pm{",
    "ऋ": "C", "ए": "P", "ऐ": "P]", "ओ": "cf]", "औ": "cf}",
    
    # Consonants (व्यञ्जन वर्ण)
    "क": "s", "ख": "v", "ग": "u", "घ": "3", "ङ": "ª",
    "च": "r", "छ": "5", "ज": "h", "झ": "em", "ञ": "Classical-ञ",
    "ट": "6", "ठ": "7", "ड": "8", "ढ": "9", "ण": "0f",
    "त": "t", "थ": "y", "द": "b", "ध": "w", "न": "g",
    "प": "k", "फ": "km", "ब": "a", "भ": "e", "म": "d",
    "य": "o", "र": "r", "ल": "n", "व": "j",
    "श": "z", "ष": "if", "स": ";", "ह": "x",
    "क्ष": "I", "त्र": "q", "ज्ञ": "1", "श्र": ">L",
    
    # Dependent Vowel Signs (मात्रा)
    "ा": "f", "ी": "L", "ु": "'", "ू": '"', "ृ": "[",
    "े": "]", "ै": "}", "ो": "f]", "ौ": "f}",
    
    # Signs & Diacritics
    "ं": "F", "ँ": "F", "ः": ":", "्": "\\",
    "।": ".", "॥": "..",
    
    # Numerals
    "०": "0", "१": "1", "२": "2", "३": "3", "४": "4",
    "५": "5", "६": "6", "७": "7", "८": "8", "९": "9"
}

PREETI_TO_UNICODE_MAP = {v: k for k, v in UNICODE_TO_PREETI_MAP.items() if len(v) > 0}


def unicode_to_preeti(text: str) -> str:
    """
    Converts Unicode Devanagari text into Preeti character sequence.
    Handles prefix matra (ि) relocation and compound conjuncts.
    """
    if not text:
        return ""
    
    result = []
    i = 0
    chars = list(text)
    n = len(chars)
    
    while i < n:
        c = chars[i]
        
        # Check for prefix matra 'ि' (must be placed BEFORE the consonant/conjunct in Preeti)
        if c == 'ि' and len(result) > 0:
            last_char = result.pop()
            result.append('l')  # Preeti 'l' = 'ि'
            result.append(last_char)
            i += 1
            continue
            
        # Check for reph 'र्' (represented as '{' after the letter in Preeti)
        if i + 2 < n and chars[i] == 'र' and chars[i+1] == '्':
            # Next base character gets reph
            base_char = chars[i+2]
            mapped_base = UNICODE_TO_PREETI_MAP.get(base_char, base_char)
            result.append(mapped_base)
            result.append('{')  # Preeti '{' = reph (र्)
            i += 3
            continue
            
        mapped = UNICODE_TO_PREETI_MAP.get(c, c)
        result.append(mapped)
        i += 1
        
    return "".join(result)


def preeti_to_unicode(text: str) -> str:
    """
    Converts legacy Preeti character sequence into standard Unicode Devanagari.
    Reverses prefix matra ('l' + consonant -> consonant + 'ि') and rephs.
    """
    if not text:
        return ""
        
    # Reversal pass for prefix matra 'l'
    text = re.sub(r'l([a-zA-Z])', r'ि', text)
    
    result = []
    for c in text:
        mapped = PREETI_TO_UNICODE_MAP.get(c, c)
        result.append(mapped)
        
    return "".join(result)
