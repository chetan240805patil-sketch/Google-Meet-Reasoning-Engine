import re
from typing import List, Dict

def extract_summary(text: str, max_sentences: int = 5) -> str:
    """Extract summary from transcript"""
    sentences = re.split(r'[.!?]+', text)
    sentences = [s.strip() for s in sentences if s.strip()]
    
    if len(sentences) <= max_sentences:
        return ". ".join(sentences) + "."
    
    summary = ". ".join(sentences[:max_sentences]) + "."
    return summary

def extract_decisions(text: str) -> List[str]:
    """Extract decisions from transcript"""
    decisions = []
    
    # Keywords that indicate decisions
    decision_keywords = [
        r"we decided to",
        r"we will",
        r"we agreed to",
        r"let's go with",
        r"decision:",
        r"decided:",
        r"we're going to",
        r"let's use",
        r"we chose",
        r"approved:",
    ]
    
    sentences = re.split(r'[.!?]+', text)
    
    for sentence in sentences:
        sentence_lower = sentence.lower().strip()
        for keyword in decision_keywords:
            if re.search(keyword, sentence_lower):
                decisions.append(sentence.strip())
                break
    
    return list(set(decisions))[:10]  # Remove duplicates, limit to 10

def extract_action_items(text: str) -> List[str]:
    """Extract action items from transcript"""
    actions = []
    
    action_keywords = [
        r"action item:",
        r"task:",
        r"to-do:",
        r"todo:",
        r"responsible:",
        r"someone needs to",
        r"we need to",
        r"please",
        r"can you",
        r"assigned to",
    ]
    
    sentences = re.split(r'[.!?]+', text)
    
    for sentence in sentences:
        sentence_lower = sentence.lower().strip()
        for keyword in action_keywords:
            if re.search(keyword, sentence_lower):
                actions.append(sentence.strip())
                break
    
    return list(set(actions))[:10]  # Remove duplicates, limit to 10

def detect_conflicts(text: str) -> List[Dict]:
    """Detect conflicts and contradictions in the transcript"""
    conflicts = []
    text_lower = text.lower()
    
    # Conflict patterns
    conflict_patterns = [
        {
            "pattern": r"(use|implement|adopt|go with)\s+(\w+)\s+.*\b(instead of|not|but|versus|vs|rather than)\s+(\w+)",
            "label": "Technology/Tool Conflict"
        },
        {
            "pattern": r"deadline.*?(monday|tuesday|wednesday|thursday|friday|next week|this week|end of month).*?deadline.*?(monday|tuesday|wednesday|thursday|friday|next week|this week|end of month)",
            "label": "Timeline Conflict"
        },
        {
            "pattern": r"(yes|agree|approved).*?but.*?(no|disagree|reject|against)",
            "label": "Agreement Contradiction"
        },
        {
            "pattern": r"(from|start)\s+(\d+)\s+.*?change.*?(from|start)\s+(\d+)",
            "label": "Numerical Conflict"
        },
        {
            "pattern": r"(budget|cost).*?(\$[\d,]+).*?(?:but|however).*?(budget|cost).*?(\$[\d,]+)",
            "label": "Budget Conflict"
        }
    ]
    
    for pattern_dict in conflict_patterns:
        matches = re.finditer(pattern_dict["pattern"], text_lower, re.IGNORECASE)
        for match in matches:
            conflicts.append({
                "type": pattern_dict["label"],
                "conflicting_items": list(match.groups()),
                "context": match.group(0).strip()
            })
    
    return conflicts

def process_transcript(text: str) -> Dict:
    """Main processing function to extract all insights"""
    summary = extract_summary(text)
    decisions = extract_decisions(text)
    actions = extract_action_items(text)
    conflicts = detect_conflicts(text)
    
    return {
        "summary": summary,
        "decisions": decisions,
        "actions": actions,
        "conflicts": conflicts
    }
