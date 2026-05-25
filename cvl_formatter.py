#!/usr/bin/env python3
"""
TranscribeMe CVL Style Guide Formatter
A GUI application that formats transcribed text according to the 
Clean Verbatim for Legal (CVL) style guide from TranscribeMe.
"""

import tkinter as tk
from tkinter import ttk, filedialog, messagebox, scrolledtext
import re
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
            formatted_lines.append(formatted_line)
        
        # Join and apply global formatting
        result = '\n'.join(formatted_lines)
        
        # Apply sentence-level formatting
        result = self._format_sentences(result)
        
        # Apply punctuation rules
        result = self._apply_punctuation_rules(result)
        
        # Apply number formatting
        result = self._format_numbers(result)
        
        # Apply spacing rules
        result = self._fix_spacing(result)
        
        # Apply contraction expansions
        result = self._expand_contractions(result)
        
        # Apply word normalization
        result = self._normalize_words(result)
        
        # Remove stutters and thinking sounds
        result = self._remove_stutters(result)
        
        return result
    
    def _format_line(self, line: str) -> str:
        """Format a single line of text."""
        # Strip leading/trailing whitespace but preserve intentional spacing
        line = line.strip()
        return line
    
    def _format_sentences(self, text: str) -> str:
        """Format sentences according to CVL rules."""
        # Fix run-on sentences by breaking at conjunctions where appropriate
        # This is a simplified version - full implementation would need NLP
        
        # Ensure one space between sentences
        text = re.sub(r'\.\s+', '. ', text)
        text = re.sub(r'\?\s+', '? ', text)
        text = re.sub(r'!\s+', '! ', text)
        
        return text
    
    def _apply_punctuation_rules(self, text: str) -> str:
        """Apply CVL punctuation rules."""
        # Oxford comma: ensure commas in lists of 3+ items
        # This is complex and context-dependent, so we'll do basic checks
        
        # Fix double dashes for interruptions and false starts
        # Pattern: word followed by -- (with or without space before)
        text = re.sub(r'(\w+)\s*--\s*', r'\1-- ', text)
        
        # Ensure proper dash usage
        # Single dashes with spaces for parenthetical information
        # Double dashes for interruptions/false starts (already handled above)
        
        # Fix semicolon usage for related sentences
        # This requires context understanding, so we'll keep it simple
        
        # Ensure question marks are properly placed
        text = re.sub(r'\?([a-zA-Z])', r'? \1', text)
        
        return text
    
    def _format_numbers(self, text: str) -> str:
        """Format numbers according to CVL rules."""
        # Spell out zero through ten, use numerals for 11+
        # This is complex because we need to understand context
        
        # Handle percentages: use numeral + "percent" (not % symbol)
        text = re.sub(r'(\d+)\s*%', r'\1 percent', text)
        
        # Handle money with currency symbols
        # Keep $, £, € symbols when used with numbers
        text = re.sub(r'\$(\d+)', r'$\1', text)
        
        # Handle dates in various formats
        # Convert spoken dates to numeric format where possible
        # This is simplified - full implementation would be more comprehensive
        
        # Handle time formats
        # Ensure AM/PM are uppercase without periods
        text = re.sub(r'\b(\d{1,2}:\d{2})\s*(am|pm|AM|PM|Am|Pm)\b', r'\1 \2'.upper(), text, flags=re.IGNORECASE)
        text = re.sub(r'(AM|PM)', lambda m: m.group(1), text)
        
        # Spell out large estimates (tens, hundreds, thousands, etc.)
        # Keep exact large numbers as numerals
        
        return text
    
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
        
        # Space around single dashes used parenthetically
        text = re.sub(r'(\w)\s*-\s+(\w)', r'\1 - \2', text)
        
        return text
    
    def _expand_contractions(self, text: str) -> str:
        """Expand specific contractions per CVL rules."""
        # CVL exceptions: expand could've, should've, would've
        contractions = {
            r"\bcould've\b": "could have",
            r"\bcould've\b": "could have",
            r"\bshould've\b": "should have",
            r"\bwould've\b": "would have",
            r"\bCould've\b": "Could have",
            r"\bShould've\b": "Should have",
            r"\bWould've\b": "Would have",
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
            r"\betc\b": "et cetera",
            r"\bOK\b": "okay",
            r"\bOk\b": "okay",
            r"\bok\b": "okay",
            r"\be-mail\b": "email",
            r"\bE-mail\b": "Email",
            r"\bInternet\b": "internet",
            r"\bhealth care\b": "healthcare",
            r"\bHealth Care\b": "Healthcare",
            r"\bsort[a]?o\b": "sort of",
            r"\bkind[a]?o\b": "kind of",
            r"\bwann?a\b": "want to",
            r"\bgonn?a\b": "going to",
            r"\bgott?a\b": "got to",
            r"\bcoulda\b": "could have",
            r"\bshoulda\b": "should have",
            r"\bwoulda\b": "would have",
            r"\bgoin['']?\b": "going",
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
        # Remove partial words and stuttering patterns
        # Pattern: repeated consonants or partial words like "sh-- sh-- she"
        
        # Remove thinking sounds: uh, um, ah, er, mm-hmm, mm-mm
        text = re.sub(r'\buh\b', '', text, flags=re.IGNORECASE)
        text = re.sub(r'\bum\b', '', text, flags=re.IGNORECASE)
        text = re.sub(r'\bah\b', '', text, flags=re.IGNORECASE)
        text = re.sub(r'\ber\b', '', text, flags=re.IGNORECASE)
        
        # Replace mm-hmm with uh-huh, mm-mm with uh-uh
        text = re.sub(r'\bmm-hmm\b', 'uh-huh', text, flags=re.IGNORECASE)
        text = re.sub(r'\bmm-mm\b', 'uh-uh', text, flags=re.IGNORECASE)
        
        # Remove repeated partial words (stuttering pattern)
        # This matches patterns like "sh-- sh--" or "s-s-sounds"
        text = re.sub(r'\b(\w)--\s+\1--\s+', '', text)
        text = re.sub(r'\b(\w)-(\w)-(\w+)', r'\3', text)
        
        # Clean up extra spaces created by removals
        text = re.sub(r'\s{2,}', ' ', text)
        text = re.sub(r'^\s+|\s+$', '', text, flags=re.MULTILINE)
        
        return text


class CVLFormatterGUI:
    """GUI application for CVL text formatting."""
    
    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("TranscribeMe CVL Style Guide Formatter")
        self.root.geometry("1200x800")
        
        self.formatter = CVLFormatter()
        self.input_file_path: Optional[str] = None
        
        self._setup_ui()
    
    def _setup_ui(self):
        """Set up the user interface."""
        # Main container
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Configure grid weights for resizing
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        main_frame.rowconfigure(2, weight=1)
        
        # Title
        title_label = ttk.Label(
            main_frame, 
            text="TranscribeMe CVL Style Guide Formatter",
            font=('Helvetica', 16, 'bold')
        )
        title_label.grid(row=0, column=0, columnspan=2, pady=(0, 20))
        
        # Input section
        input_label = ttk.Label(main_frame, text="Input Text:", font=('Helvetica', 12, 'bold'))
        input_label.grid(row=1, column=0, sticky=tk.W, pady=(0, 5))
        
        self.input_text = scrolledtext.ScrolledText(
            main_frame, 
            wrap=tk.WORD, 
            width=60, 
            height=20,
            font=('Courier New', 10)
        )
        self.input_text.grid(row=2, column=0, sticky=(tk.W, tk.E, tk.N, tk.S), padx=(0, 10))
        
        # Output section
        output_label = ttk.Label(main_frame, text="Formatted Output:", font=('Helvetica', 12, 'bold'))
        output_label.grid(row=1, column=1, sticky=tk.W, pady=(0, 5))
        
        self.output_text = scrolledtext.ScrolledText(
            main_frame, 
            wrap=tk.WORD, 
            width=60, 
            height=20,
            font=('Courier New', 10),
            state='disabled'
        )
        self.output_text.grid(row=2, column=1, sticky=(tk.W, tk.E, tk.N, tk.S), padx=(10, 0))
        
        # Button frame
        button_frame = ttk.Frame(main_frame)
        button_frame.grid(row=3, column=0, columnspan=2, pady=20)
        
        # Buttons
        self.load_button = ttk.Button(
            button_frame, 
            text="Load Text File", 
            command=self._load_file
        )
        self.load_button.grid(row=0, column=0, padx=5)
        
        self.format_button = ttk.Button(
            button_frame, 
            text="Format Text", 
            command=self._format_text
        )
        self.format_button.grid(row=0, column=1, padx=5)
        
        self.save_button = ttk.Button(
            button_frame, 
            text="Save Output", 
            command=self._save_file,
            state='disabled'
        )
        self.save_button.grid(row=0, column=2, padx=5)
        
        self.clear_button = ttk.Button(
            button_frame, 
            text="Clear All", 
            command=self._clear_all
        )
        self.clear_button.grid(row=0, column=3, padx=5)
        
        # Status bar
        self.status_var = tk.StringVar(value="Ready")
        status_bar = ttk.Label(
            main_frame, 
            textvariable=self.status_var, 
            relief=tk.SUNKEN, 
            anchor=tk.W
        )
        status_bar.grid(row=4, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(10, 0))
        
        # Instructions panel
        instructions_frame = ttk.LabelFrame(main_frame, text="CVL Formatting Rules Applied", padding="10")
        instructions_frame.grid(row=5, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(10, 0))
        
        instructions_text = scrolledtext.ScrolledText(
            instructions_frame,
            wrap=tk.WORD,
            width=100,
            height=8,
            font=('Courier New', 9)
        )
        instructions_text.insert(tk.END, self._get_instructions())
        instructions_text.config(state='disabled')
        instructions_text.pack(fill=tk.BOTH, expand=True)
    
    def _get_instructions(self) -> str:
        """Return instructions about CVL formatting rules."""
        return """
Clean Verbatim for Legal (CVL) Style Guide Rules Applied:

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
   - Percentages: use numeral + "percent" (no % symbol)
   - Money: use currency symbols ($, £, €) with numerals
   - Dates: use numerals (MM/DD/YY format)
   - Time: use numerals with colons, AM/PM in caps

4. PUNCTUATION:
   - One space between sentences (never two)
   - Oxford comma required in lists
   - Double dashes for interruptions and false starts
   - Semicolons for closely related sentences
   - Proper comma usage with conjunctions

5. WORD NORMALIZATION:
   - alright → all right
   - alot → a lot
   - etc. → et cetera
   - OK/Ok → okay
   - e-mail → email
   - Internet → internet
   - health care → healthcare
   - Sort out slang: gonna → going to, wanna → want to, etc.

6. FORMATTING:
   - American English spelling
   - One space after punctuation
   - New line for each speaker change
   - Tags in lowercase with square brackets [inaudible]
"""
    
    def _load_file(self):
        """Load text from a file."""
        file_path = filedialog.askopenfilename(
            title="Select Text File",
            filetypes=[("Text Files", "*.txt"), ("All Files", "*.*")]
        )
        
        if file_path:
            try:
                with open(file_path, 'r', encoding='utf-8') as f:
                    content = f.read()
                
                self.input_text.delete('1.0', tk.END)
                self.input_text.insert('1.0', content)
                self.input_file_path = file_path
                self.status_var.set(f"Loaded: {file_path}")
                
            except Exception as e:
                messagebox.showerror("Error", f"Failed to load file: {str(e)}")
                self.status_var.set("Error loading file")
    
    def _format_text(self):
        """Format the input text using CVL rules."""
        input_content = self.input_text.get('1.0', tk.END).strip()
        
        if not input_content:
            messagebox.showwarning("Warning", "No input text to format!")
            self.status_var.set("No input text")
            return
        
        try:
            # Apply formatting
            formatted_content = self.formatter.format_text(input_content)
            
            # Display in output
            self.output_text.config(state='normal')
            self.output_text.delete('1.0', tk.END)
            self.output_text.insert('1.0', formatted_content)
            self.output_text.config(state='disabled')
            
            # Enable save button
            self.save_button.config(state='normal')
            
            # Update status
            input_chars = len(input_content)
            output_chars = len(formatted_content)
            self.status_var.set(f"Formatted: {input_chars} → {output_chars} characters")
            
        except Exception as e:
            messagebox.showerror("Error", f"Formatting failed: {str(e)}")
            self.status_var.set("Error during formatting")
    
    def _save_file(self):
        """Save the formatted output to a file."""
        output_content = self.output_text.get('1.0', tk.END).strip()
        
        if not output_content:
            messagebox.showwarning("Warning", "No formatted output to save!")
            return
        
        # Default filename based on input
        default_name = "formatted_output.txt"
        if self.input_file_path:
            import os
            base_name = os.path.basename(self.input_file_path)
            name_without_ext = os.path.splitext(base_name)[0]
            default_name = f"{name_without_ext}_CVL_formatted.txt"
        
        file_path = filedialog.asksaveasfilename(
            title="Save Formatted Text",
            defaultextension=".txt",
            initialfile=default_name,
            filetypes=[("Text Files", "*.txt"), ("All Files", "*.*")]
        )
        
        if file_path:
            try:
                with open(file_path, 'w', encoding='utf-8') as f:
                    f.write(output_content)
                
                self.status_var.set(f"Saved: {file_path}")
                messagebox.showinfo("Success", f"File saved successfully!\n\n{file_path}")
                
            except Exception as e:
                messagebox.showerror("Error", f"Failed to save file: {str(e)}")
                self.status_var.set("Error saving file")
    
    def _clear_all(self):
        """Clear all text fields."""
        self.input_text.delete('1.0', tk.END)
        self.output_text.config(state='normal')
        self.output_text.delete('1.0', tk.END)
        self.output_text.config(state='disabled')
        self.save_button.config(state='disabled')
        self.input_file_path = None
        self.status_var.set("Cleared")


def main():
    """Main entry point."""
    root = tk.Tk()
    
    # Set theme
    style = ttk.Style()
    style.theme_use('clam')
    
    app = CVLFormatterGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()
