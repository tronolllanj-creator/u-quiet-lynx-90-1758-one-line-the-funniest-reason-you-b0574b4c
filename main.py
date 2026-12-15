# Standard library imports
import os
import sys

# Verbatim string constant required by specification
LINE = "I spent an hour chasing my own rogue toupee across the highway before it boarded a city bus."

def main():
    # Determine output directory from environment or default to /output
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    
    # Prepare content with a single newline
    content = LINE + "\n"
    
    # Validate content length, non-empty stripped state, and single line
    stripped = LINE.strip()
    if not (1 <= len(stripped) <= 200) or "\n" in LINE or "\r" in LINE or content.count(chr(10)) != 1:
        raise ValueError("Content does not meet validation rules")
        
    # Ensure the primary output directory exists
    os.makedirs(out_dir, exist_ok=True)
    primary_path = os.path.join(out_dir, "entry.txt")
    
    # Write to primary path
    with open(primary_path, "w", encoding="utf-8") as f:
        f.write(content)
        
    # Best-effort write to /output if different from out_dir
    if out_dir != "/output":
        try:
            os.makedirs("/output", exist_ok=True)
            secondary_path = os.path.join("/output", "entry.txt")
            with open(secondary_path, "w", encoding="utf-8") as f:
                f.write(content)
        except Exception:
            pass
            
    # Print output path and character count of the line (excluding newline)
    print(f"{primary_path} {len(LINE)}")

if __name__ == "__main__":
    main()
