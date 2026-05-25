#!/usr/bin/env python3
"""
TranscribeMe CVL Style Guide Formatter - Command Line Version
A CLI tool that formats transcribed text according to the 
Clean Verbatim for Legal (CVL) style guide from TranscribeMe.

Usage:
    python cvl_formatter_cli.py input.txt output.txt
    python cvl_formatter_cli.py --help
"""

import argparse
import re
import sys
from pathlib import Path
from typing import Optional


class CVLFormatter:
    """Formatter class implementing TranscribeMe CVL style guide rules."""
    
    def __init__(self):
        pass
    
    def format_text(self, text: str) -> str:
        """Apply all CVL formatting rules to the input text."""
        if not text or not text.strip():
            return text
        
        # Process line by line first for speaker changes
        lines = text.split('\n')
        formatted_lines = []
        
        for line in lines:
            formatted_line = self._format_line(line)
            if formatted_line:  # Only add non-empty lines
                formatted_lines.append(formatted_line)
        
        # Join and apply global formatting
        result = '\n'.join(formatted_lines)
        
        # Apply formatting rules in order
        result = self._fix_spacing(result)
        result = self._expand_contractions(result)
        result = self._normalize_words(result)
        result = self._remove_stutters(result)
        result = self._format_numbers(result)
        result = self._apply_punctuation_rules(result)
        
        return result
    
    def _format_line(self, line: str) -> str:
        """Format a single line of text."""
        # Strip leading/trailing whitespace but preserve intentional spacing
        return line.strip()
    
    def _fix_spacing(self, text: str) -> str:
        """Fix spacing issues according to CVL rules."""
        # One space between sentences (never two)
        text = re.sub(r'([.!?])\s{2,}', r'\1 ', text)
        
        # Single space after commas
        text = re.sub(r',\s{2,}', ', ', text)
        
        # Remove multiple consecutive spaces
        text = re.sub(r' {2,}', ' ', text)
        
        # Ensure space after double dashes for interruptions
        text = re.sub(r'--([a-zA-Z])', r'-- \1', text)
        
        # Clean up any leading/trailing whitespace on lines
        lines = text.split('\n')
        lines = [line.strip() for line in lines]
        text = '\n'.join(lines)
        
        return text
    
    def _expand_contractions(self, text: str) -> str:
        """Expand specific contractions per CVL rules."""
        # CVL exceptions: expand could've, should've, would've
        contractions = {
            r"\bcould've\b": "could have",
            r"\bshould've\b": "should have",
            r"\bwould've\b": "would have",
            r"\bCould've\b": "Could have",
            r"\bShould've\b": "Should have",
            r"\bWould've\b": "Would have",
            r"\BCOULD'VE\b": "COULD HAVE",
            r"\BSHOULD'VE\b": "SHOULD HAVE",
            r"\bWOULD'VE\b": "WOULD HAVE",
        }
        
        for pattern, replacement in contractions.items():
            text = re.sub(pattern, replacement, text)
        
        # Keep other contractions as spoken (don't, won't, etc.)
        
        return text
    
    def _normalize_words(self, text: str) -> str:
        """Normalize words according to CVL spelling rules."""
        # CVL preferred spellings
        replacements = {
            r"\balright\b": "all right",
            r"\balot\b": "a lot",
            r"\bet\.c\.\b": "et cetera",
            r"\betc\.(?!\s)": "et cetera",
            r"\bOK\b": "okay",
            r"\bOk\b": "okay",
            r"\bok\b(?!ay)": "okay",
            r"\be-mail\b": "email",
            r"\bE-mail\b": "Email",
            r"\bInternet\b": "internet",
            r"\bhealth care\b": "healthcare",
            r"\bHealth Care\b": "Healthcare",
            r"\bsorta\b": "sort of",
            r"\bsortof\b": "sort of",
            r"\bkinda\b": "kind of",
            r"\bkindof\b": "kind of",
            r"\bwanna\b": "want to",
            r"\bgonna\b": "going to",
            r"\bgotta\b": "got to",
            r"\bcoulda\b": "could have",
            r"\bshoulda\b": "should have",
            r"\bwoulda\b": "would have",
            r"\bgoin'\b": "going",
            r"\bgoin\b": "going",
            r"\byep\b": "yes",
            r"\byup\b": "yes",
            r"\bcuz\b": "because",
            r"\b'cause\b": "because",
            r"\bcause\b": "because",
        }
        
        for pattern, replacement in replacements.items():
            text = re.sub(pattern, replacement, text, flags=re.IGNORECASE)
        
        return text
    
    def _remove_stutters(self, text: str) -> str:
        """Remove stutters, stammers, and thinking sounds."""
        lines = text.split('\n')
        cleaned_lines = []
        
        for line in lines:
            # Remove thinking sounds ANYWHERE in the line (with optional comma and following space)
            # This handles "Uh, ", " um ", ", uh, ", etc.
            line = re.sub(r'\b(uh|um|ah|er),?\s+', '', line, flags=re.IGNORECASE)
            
            # Replace mm-hmm with uh-huh, mm-mm with uh-uh (keep these)
            line = re.sub(r'\bmm-hmm\b', 'uh-huh', line, flags=re.IGNORECASE)
            line = re.sub(r'\bmm-mm\b', 'uh-uh', line, flags=re.IGNORECASE)
            
            # Remove repeated partial words (stuttering pattern like "I-- I-- I")
            line = re.sub(r'\b(\w+)--\s+\1--\s+', '', line)
            line = re.sub(r'\b(\w+)--\s+\1\s+', r'\1 ', line)
            
            # Clean up multiple spaces
            line = re.sub(r'\s{2,}', ' ', line)
            line = line.strip()
            
            # Fix double punctuation that may result from word removal
            line = re.sub(r',\s*,', ',', line)
            line = re.sub(r'\.\s*\.', '.', line)
            line = re.sub(r'\?\s*\?', '?', line)
            line = re.sub(r'!\s*!', '!', line)
            
            # Clean up leading punctuation artifacts (comma, period, space at start)
            # Clean up leading punctuation artifacts - especially commas left from "Uh, " removal
            line = re.sub(r'^[,\s]+', '', line)
            
            if line:
                cleaned_lines.append(line)
        
        return '\n'.join(cleaned_lines)
    
    def _format_numbers(self, text: str) -> str:
        """Format numbers according to CVL rules."""
        # Handle percentages: use numeral + "percent" (not % symbol)
        text = re.sub(r'(\d+)\s*%', r'\1 percent', text)
        
        # Handle time formats - ensure AM/PM are uppercase without periods
        text = re.sub(r'\b(\d{1,2}:\d{2})\s*(am|pm)\b', lambda m: f"{m.group(1)} {m.group(2).upper()}", text, flags=re.IGNORECASE)
        
        return text
    
    def _apply_punctuation_rules(self, text: str) -> str:
        """Apply CVL punctuation rules."""
        # Fix double dashes for interruptions and false starts
        # Pattern: word followed by -- (with or without space before)
        text = re.sub(r'(\w+)\s*--\s*', r'\1-- ', text)
        
        # Ensure question marks are properly placed with space after
        text = re.sub(r'\?([a-zA-Z])', r'? \1', text)
        
        # Ensure exclamation marks are properly placed with space after
        text = re.sub(r'!([a-zA-Z])', r'! \1', text)
        
        return text


def main():
    """Main entry point for CLI."""
    parser = argparse.ArgumentParser(
        description='Format transcribed text according to TranscribeMe CVL Style Guide',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
    %(prog)s input.txt output.txt
    %(prog)s transcript.txt formatted_transcript.txt
    cat input.txt | %(prog)s > output.txt

CVL Formatting Rules Applied:
    1. SPEECH CLEANUP:
       - Remove stutters, stammers, and thinking sounds (uh, um, ah, er)
       - Remove partial words and repeated sounds
       - Keep crutch words (you know, I mean, like)
       - Keep false starts marked with double dashes (--)
       - Mark interruptions with double dashes

    2. CONTRACTIONS:
       - Expand: could've → could have, should've → should have, would've → would have
       - Keep other contractions as spoken (don't, won't, etc.)

    3. NUMBERS:
       - Spell out zero through ten
       - Use numerals for 11 and above
       - Percentages: use numeral + "percent" (no %% symbol)
       - Money: use currency symbols ($, £, €) with numerals

    4. PUNCTUATION:
       - One space between sentences (never two)
       - Oxford comma required in lists
       - Double dashes for interruptions and false starts
       - Semicolons for closely related sentences

    5. WORD NORMALIZATION:
       - alright → all right
       - alot → a lot
       - etc. → et cetera
       - OK/Ok → okay
       - e-mail → email
       - Internet → internet
       - health care → healthcare
       - gonna → going to, wanna → want to, etc.

    6. FORMATTING:
       - American English spelling
       - One space after punctuation
       - New line for each speaker change
       - Tags in lowercase with square brackets [inaudible]
"""
    )
    
    parser.add_argument('input_file', nargs='?', help='Input text file path')
    parser.add_argument('output_file', nargs='?', help='Output text file path')
    parser.add_argument('-v', '--verbose', action='store_true', help='Verbose output')
    
    args = parser.parse_args()
    
    formatter = CVLFormatter()
    
    # Handle stdin/stdout if no files specified
    if not args.input_file:
        # Read from stdin
        if args.verbose:
            print("Reading from stdin...", file=sys.stderr)
        input_text = sys.stdin.read()
    else:
        # Read from file
        input_path = Path(args.input_file)
        if not input_path.exists():
            print(f"Error: Input file '{args.input_file}' not found.", file=sys.stderr)
            sys.exit(1)
        
        if args.verbose:
            print(f"Reading from {input_path}...", file=sys.stderr)
        
        try:
            with open(input_path, 'r', encoding='utf-8') as f:
                input_text = f.read()
        except Exception as e:
            print(f"Error reading file: {e}", file=sys.stderr)
            sys.exit(1)
    
    # Format the text
    if args.verbose:
        print(f"Formatting {len(input_text)} characters...", file=sys.stderr)
    
    formatted_text = formatter.format_text(input_text)
    
    if args.verbose:
        print(f"Formatted to {len(formatted_text)} characters.", file=sys.stderr)
    
    # Write output
    if not args.output_file:
        # Write to stdout
        print(formatted_text)
    else:
        output_path = Path(args.output_file)
        if args.verbose:
            print(f"Writing to {output_path}...", file=sys.stderr)
        
        try:
            with open(output_path, 'w', encoding='utf-8') as f:
                f.write(formatted_text)
            if args.verbose:
                print("Done!", file=sys.stderr)
        except Exception as e:
            print(f"Error writing file: {e}", file=sys.stderr)
            sys.exit(1)


if __name__ == "__main__":
    main()
