# League of Legends Auto-Queue Script

## Description

This Python script automates the League of Legends matchmaking process by automatically clicking through the queue sequence. The script uses image recognition to detect and click specific UI elements in the League of Legends client.

## Features

- **Window Detection**: Automatically finds and focuses on the League of Legends client window
- **Image Recognition**: Uses OpenCV-powered image matching to locate UI elements
- **Robust Error Handling**: Continues operation even if images aren't found immediately
- **Multi-step Automation**: Handles the complete queue process from launch to match acceptance

## Workflow

The script follows this automated sequence:

1. **Window Focus**: Searches for and activates the League of Legends client window
2. **Launch Game**: Finds and clicks the League of Legends icon (`LolIcon.png`)
3. **Start Queue**: Locates and clicks the "Find Match" button (`FindMatch.png`)
4. **Accept Match**: Waits indefinitely for the "Accept Match" popup and clicks it (`AcceptMatch.png`)

## Requirements

### Python Packages
- `pyautogui` - For screen automation and mouse control
- `pygetwindow` - For window management and focusing
- `opencv-python` - For advanced image recognition with confidence matching
- `time` - For adding delays between actions (built-in)

### Image Files
The script requires these screenshot files to be present in the same directory:
- `LolIcon.png` - Screenshot of the League of Legends launch icon
- `FindMatch.png` - Screenshot of the "Find Match" button
- `AcceptMatch.png` - Screenshot of the "Accept Match" popup button

## Installation

1. **Clone or download** this repository to your local machine
2. **Install required packages**:
   ```bash
   pip install pyautogui pygetwindow opencv-python
   ```
3. **Prepare image files**: Take screenshots of the required UI elements and save them as PNG files in the script directory

## Usage

1. **Start League of Legends client** (or have it ready to launch)
2. **Run the script**:
   ```bash
   python AcceptGameScript.py
   ```
3. **Monitor the console output** to see the script's progress
4. **Stop the script** anytime by pressing `Ctrl+C`

## Configuration

### Image Confidence
The script uses a confidence level of 0.8 (80%) for image matching. If images aren't being detected reliably, you may need to:
- Take new screenshots with better quality
- Adjust the confidence level in the code
- Ensure screenshots match your screen resolution and UI scaling

### Window Titles
The script searches for these window titles:
- "League of Legends"
- "League of Legends (TM) Client"
- "Riot Client"

If your client has a different window title, add it to the `possible_titles` list in the code.

## Safety Features

- **Error Recovery**: If image detection fails, the script tries alternative methods
- **Continuous Operation**: Won't crash if images aren't immediately found
- **User Control**: Can be stopped anytime with Ctrl+C
- **Status Updates**: Provides console feedback for each action

## Troubleshooting

### Common Issues

1. **"Module not found" errors**:
   - Install missing packages: `pip install pyautogui pygetwindow opencv-python`

2. **Images not detected**:
   - Ensure PNG files are in the same directory as the script
   - Take new screenshots that exactly match your current UI
   - Check that League of Legends is visible on screen

3. **Window not found**:
   - Make sure League of Legends client is running
   - Check if the window title matches those in the script

4. **Script clicks wrong location**:
   - Retake screenshots with exact UI elements
   - Ensure screenshots don't include extra borders or backgrounds

## File Structure

```
lolScript/
├── AcceptGameScript.py    # Main automation script
├── README.md             # This documentation file
├── LolIcon.png          # League of Legends icon screenshot
├── FindMatch.png        # Find Match button screenshot
└── AcceptMatch.png      # Accept Match popup screenshot
```

## Disclaimer

This script is for educational purposes. Use responsibly and in accordance with Riot Games' Terms of Service. Automated gameplay tools may violate game policies, so use at your own discretion.

## License

This project is provided as-is for educational purposes. Feel free to modify and distribute according to your needs.
