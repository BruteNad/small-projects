import os
import sys
from PIL import Image
import image_filters

# This sets up terminal Tab-completion for file paths
try:
    import readline
    readline.set_completer_delims(' \t\n;')
    readline.parse_and_bind("tab: complete")
except ImportError:
    # Readline isn't natively available on standard Windows terminals
    # but works perfectly on Linux, macOS, and Git Bash/WSL
    pass

def main():
    print("--- Naive Image Editor ---")
    
    img_path = input("Enter the input image path (Press Tab to autocomplete): ").strip()
    if not os.path.exists(img_path):
        print("Error: File not found.")
        return

    try:
        img = Image.open(img_path)
        img = image_filters.image_to_4c(img)
    except Exception as e:
        print(f"Error loading image: {e}")
        return

    while True:
        print("\nAvailable Filters:")
        print("1. Grayscale")
        print("2. Invert Colors")
        print("3. Scale a Channel")
        print("4. Exit and Save")
        
        choice = input("Select an option (1-4): ").strip()

        if choice == "1":
            img = image_filters.grayscale(img)
            print("Grayscale applied.")
            
        elif choice == "2":
            img = image_filters.color_inverter(img)
            print("Colors inverted.")
            
        elif choice == "3":
            channel = input("Enter channel (R, G, B, A): ").strip().upper()
            val = int(input("Enter new value (0-255): ").strip())
            img = image_filters.channel_scale(img, val, channel)
            print(f"Channel {channel} scaled.")
            
        elif choice == "4":
            output_name = input("Enter the output filename or path to save (e.g., edited.png): ").strip()
            
            # Default fallback if they just hit Enter
            if not output_name:
                output_name = f"output_{os.path.basename(img_path)}"
                
            try:
                img.save(output_name)
                print(f"Image saved successfully as: {output_name}")
            except Exception as e:
                print(f"Error saving file: {e}")
                
            print("Goodbye!")
            break
            
        else:
            print("Invalid choice. Please select 1, 2, 3, or 4.")

if __name__ == "__main__":
    main()