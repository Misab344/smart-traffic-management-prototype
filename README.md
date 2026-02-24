# Smart Traffic Management (Prototype)

A minimal traffic signal controller simulation for a 4-way intersection.

## How it works
- User enters traffic density (0–100) for N/S/E/W
- Direction with the highest density gets GREEN
- Green time is calculated using a simple rule

## Run
```bash
python app.py