import streamlit as st
import os
import random
from pathlib import Path
from datetime import datetime, timedelta
import pytz

# Page config
st.set_page_config(page_title="Designer Guesser Game", page_icon="👗", layout="centered")

# Set timezone to Eastern
EASTERN = pytz.timezone('America/New_York')

# Designer data with signature codes
DESIGNERS = {
    "Chanel": {
        "folder": "Chanel_Images",
        "codes": ["pearls", "tweed", "chains", "camellia", "quilting", "black_white_gold", "boxy_jacket"]
    },
    "Versace": {
        "folder": "Versace_Images",
        "codes": ["medusa", "greek_key", "baroque", "gold_hardware", "safety_pins", "bold_colors", "bodycon"]
    },
    "Prada": {
        "folder": "Prada_Images",
        "codes": ["nylon", "minimal", "geometric", "triangle_logo", "clean_lines", "intellectual", "muted_colors"]
    },
    "Dolce & Gabbana": {
        "folder": "DolceGabbana_Images",
        "codes": ["sicilian", "corsetry", "lace", "leopard", "catholic_imagery", "red_roses", "maiolica"]
    },
    "Vivienne Westwood": {
        "folder": "VivienneWestwood_Images",
        "codes": ["tartan", "corsetry", "orb_logo", "punk", "historical", "asymmetry", "political"]
    },
    "Gucci": {
        "folder": "Gucci_Images",
        "codes": ["horsebit", "red_green_stripe", "maximalist_florals", "eclectic", "logo_mania", "androgynous"]
    },
    "Ralph Lauren": {
        "folder": "RalphLauren_Images",
        "codes": ["american_flag", "cable_knit", "equestrian", "nautical_stripes", "safari", "preppy"]
    },
    "Dior": {
        "folder": "Dior_Images",
        "codes": ["bar_jacket", "new_look", "full_skirts", "nipped_waist", "romantic", "toile_de_jouy"]
    },
    "Balmain": {
        "folder": "Balmain_Images",
        "codes": ["military", "structured_shoulders", "gold_buttons", "embellishment", "power_dressing", "double_breasted"]
    },
    "Rick Owens": {
        "folder": "RickOwens_Images",
        "codes": ["draping", "monochrome_black", "elongated", "leather", "dystopian", "architectural", "avant_garde"]
    }
}

# Scoring relationships - which designers share DNA
DESIGNER_RELATIONSHIPS = {
    "Chanel": {"Versace": 3, "Prada": 2, "Dior": 3, "Dolce & Gabbana": 1, "Vivienne Westwood": 1, "Gucci": 2, "Ralph Lauren": 1, "Balmain": 2, "Rick Owens": 1},
    "Versace": {"Chanel": 3, "Dolce & Gabbana": 4, "Vivienne Westwood": 2, "Prada": 1, "Dior": 2, "Gucci": 3, "Ralph Lauren": 1, "Balmain": 3, "Rick Owens": 1},
    "Prada": {"Chanel": 2, "Versace": 1, "Dolce & Gabbana": 1, "Vivienne Westwood": 1, "Dior": 2, "Gucci": 1, "Ralph Lauren": 1, "Balmain": 1, "Rick Owens": 2},
    "Dolce & Gabbana": {"Versace": 4, "Vivienne Westwood": 3, "Chanel": 1, "Prada": 1, "Dior": 2, "Gucci": 3, "Ralph Lauren": 1, "Balmain": 2, "Rick Owens": 1},
    "Vivienne Westwood": {"Dolce & Gabbana": 3, "Versace": 2, "Chanel": 1, "Prada": 1, "Dior": 2, "Gucci": 2, "Ralph Lauren": 1, "Balmain": 2, "Rick Owens": 3},
    "Gucci": {"Versace": 3, "Dolce & Gabbana": 3, "Chanel": 2, "Vivienne Westwood": 2, "Prada": 1, "Dior": 2, "Ralph Lauren": 1, "Balmain": 2, "Rick Owens": 1},
    "Ralph Lauren": {"Chanel": 1, "Versace": 1, "Prada": 1, "Dolce & Gabbana": 1, "Vivienne Westwood": 1, "Gucci": 1, "Dior": 2, "Balmain": 1, "Rick Owens": 1},
    "Dior": {"Chanel": 3, "Versace": 2, "Prada": 2, "Dolce & Gabbana": 2, "Vivienne Westwood": 2, "Gucci": 2, "Ralph Lauren": 2, "Balmain": 3, "Rick Owens": 1},
    "Balmain": {"Versace": 3, "Dolce & Gabbana": 2, "Chanel": 2, "Vivienne Westwood": 2, "Gucci": 2, "Dior": 3, "Prada": 1, "Ralph Lauren": 1, "Rick Owens": 1},
    "Rick Owens": {"Prada": 2, "Vivienne Westwood": 3, "Versace": 1, "Chanel": 1, "Dolce & Gabbana": 1, "Gucci": 1, "Ralph Lauren": 1, "Dior": 1, "Balmain": 1}
}

def get_score_title(score):
    """Get title based on score"""
    if score <= 10:
        return "Fashion School Dropout"
    elif score <= 25:
        return "Fashion Week Newbie"
    elif score <= 40:
        return "Front Row Hopeful"
    else:  # 41-50
        return "Editor-in-Chief Status"

def get_current_date_et():
    """Get current date in Eastern Time"""
    return datetime.now(EASTERN).date()

def get_all_images():
    """Get all available images by designer"""
    all_images = {}
    for designer, info in DESIGNERS.items():
        folder_path = Path("images") / info["folder"]
        if folder_path.exists():
            images = (list(folder_path.glob("*.jpg")) + list(folder_path.glob("*.jpeg")) + 
                     list(folder_path.glob("*.png")) + list(folder_path.glob("*.JPG")) + 
                     list(folder_path.glob("*.JPEG")) + list(folder_path.glob("*.PNG")))
            if images:
                all_images[designer] = images
    return all_images

def select_daily_images():
    """Select 5 random images for today's daily challenge"""
    all_images = get_all_images()
    selected = []
    
    # Get seed based on today's date for consistency
    today = get_current_date_et()
    random.seed(str(today))
    
    # Pick 5 random images from random designers
    available_designers = list(all_images.keys())
    for _ in range(5):
        if not available_designers:
            break
        designer = random.choice(available_designers)
        if all_images[designer]:
            image = random.choice(all_images[designer])
            selected.append((designer, image))
            # Remove used image
            all_images[designer].remove(image)
            if not all_images[designer]:
                available_designers.remove(designer)
    
    # Reset random seed
    random.seed()
    return selected

def get_random_image_practice(exclude_images):
    """Select random image for practice mode, excluding daily challenge images"""
    all_images = get_all_images()
    
    # Remove excluded images
    for designer, excluded_paths in exclude_images.items():
        if designer in all_images:
            all_images[designer] = [img for img in all_images[designer] if img not in excluded_paths]
    
    # Pick random designer with available images
    available_designers = [d for d in all_images.keys() if all_images[d]]
    if not available_designers:
        return None, None
    
    designer = random.choice(available_designers)
    image = random.choice(all_images[designer])
    return designer, image

def calculate_score(correct_designer, guessed_designer):
    """Calculate score based on how close the guess was"""
    if correct_designer == guessed_designer:
        return 10
    elif guessed_designer in DESIGNER_RELATIONSHIPS.get(correct_designer, {}):
        return DESIGNER_RELATIONSHIPS[correct_designer][guessed_designer]
    else:
        return 0

def get_time_until_next_challenge():
    """Get time remaining until next daily challenge"""
    now = datetime.now(EASTERN)
    tomorrow = (now + timedelta(days=1)).replace(hour=0, minute=0, second=0, microsecond=0)
    time_diff = tomorrow - now
    hours = time_diff.seconds // 3600
    minutes = (time_diff.seconds % 3600) // 60
    return hours, minutes

# Initialize session state
if 'game_mode' not in st.session_state:
    st.session_state.game_mode = None
if 'current_designer' not in st.session_state:
    st.session_state.current_designer = None
if 'current_image' not in st.session_state:
    st.session_state.current_image = None
if 'score' not in st.session_state:
    st.session_state.score = 0
if 'round' not in st.session_state:
    st.session_state.round = 0
if 'answered' not in st.session_state:
    st.session_state.answered = False
if 'daily_images' not in st.session_state:
    st.session_state.daily_images = []
if 'daily_current_index' not in st.session_state:
    st.session_state.daily_current_index = 0
if 'last_daily_date' not in st.session_state:
    st.session_state.last_daily_date = None
if 'daily_completed' not in st.session_state:
    st.session_state.daily_completed = False
if 'daily_final_score' not in st.session_state:
    st.session_state.daily_final_score = None

# Title
st.title("👗 Designer Guesser Game")

# Check if it's a new day and reset daily challenge
current_date = get_current_date_et()
if st.session_state.last_daily_date != current_date:
    st.session_state.daily_completed = False
    st.session_state.daily_final_score = None
    st.session_state.last_daily_date = current_date

# Mode selection screen
if st.session_state.game_mode is None:
    st.write("### Choose Your Mode")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.write("#### 🏆 Daily Challenge")
        st.write("• 5 rounds")
        st.write("• Score out of 50")
        st.write("• One game per day")
        st.write("• New challenge at midnight ET")
        
        if st.session_state.daily_completed:
            st.info(f"✅ Today's challenge complete! Score: {st.session_state.daily_final_score}/50")
            hours, minutes = get_time_until_next_challenge()
            st.write(f"Next challenge in: {hours}h {minutes}m")
            
            if st.button("View Results", key="view_results"):
                st.session_state.game_mode = "daily_results"
                st.rerun()
        else:
            if st.button("Play Daily Challenge", type="primary", key="daily_btn"):
                st.session_state.game_mode = "daily"
                st.session_state.score = 0
                st.session_state.round = 0
                st.session_state.answered = False
                st.session_state.daily_images = select_daily_images()
                st.session_state.daily_current_index = 0
                st.rerun()
    
    with col2:
        st.write("#### 🎮 Practice Mode")
        st.write("• Unlimited rounds")
        st.write("• Practice anytime")
        st.write("• Learn the designers")
        st.write("• No daily limit")
        
        if st.button("Play Practice Mode", type="primary", key="practice_btn"):
            st.session_state.game_mode = "practice"
            st.session_state.score = 0
            st.session_state.round = 0
            st.session_state.answered = False
            st.rerun()

# Daily Challenge Results Screen
elif st.session_state.game_mode == "daily_results":
    score = st.session_state.daily_final_score
    title = get_score_title(score)
    
    st.write("### 🏆 Today's Challenge Complete!")
    st.write(f"## {title}")
    st.write(f"### Your Score: {score}/50")
    
    # Show a random image from today's challenge
    if st.session_state.daily_images:
        random_designer, random_image = random.choice(st.session_state.daily_images)
        st.image(str(random_image), width=350, caption=f"From today's challenge: {random_designer}")
    
    hours, minutes = get_time_until_next_challenge()
    st.info(f"⏰ Next challenge available in: {hours}h {minutes}m")
    
    st.write("Come back tomorrow for a new challenge!")
    
    col1, col2 = st.columns(2)
    with col1:
        if st.button("Play Practice Mode", type="primary"):
            st.session_state.game_mode = "practice"
            st.session_state.score = 0
            st.session_state.round = 0
            st.session_state.answered = False
            st.rerun()
    
    with col2:
        if st.button("Back to Menu"):
            st.session_state.game_mode = None
            st.rerun()

# Daily Challenge Mode
elif st.session_state.game_mode == "daily":
    # Sidebar
    with st.sidebar:
        st.header("Daily Challenge")
        st.metric("Round", f"{st.session_state.round}/5")
        st.metric("Current Score", f"{st.session_state.score}/50")
        
        if st.button("Exit to Menu"):
            st.session_state.game_mode = None
            st.rerun()
    
    # Check if challenge is complete
    if st.session_state.round >= 5:
        st.session_state.daily_completed = True
        st.session_state.daily_final_score = st.session_state.score
        st.session_state.game_mode = "daily_results"
        st.rerun()
    
    # Get current image
    if st.session_state.daily_current_index < len(st.session_state.daily_images):
        designer, image_path = st.session_state.daily_images[st.session_state.daily_current_index]
        st.session_state.current_designer = designer
        st.session_state.current_image = image_path
        
        # Display image (smaller size)
        st.image(str(st.session_state.current_image), width=350)
        
        if st.session_state.answered:
            st.success(f"The correct answer was: **{st.session_state.current_designer}**")
            
            if st.button("Next Round →", type="primary"):
                st.session_state.round += 1
                st.session_state.daily_current_index += 1
                st.session_state.answered = False
                st.rerun()
        else:
            st.write("### Who designed this look?")
            
            guess = st.selectbox(
                "Select a designer:",
                ["Select..."] + list(DESIGNERS.keys()),
                key="daily_guess"
            )
            
            if st.button("Submit Guess", type="primary", disabled=(guess == "Select...")):
                points = calculate_score(st.session_state.current_designer, guess)
                st.session_state.score += points
                st.session_state.answered = True
                
                if points == 10:
                    st.balloons()
                    st.success(f"🎉 Perfect! +{points} points!")
                elif points > 0:
                    st.info(f"✨ Close! These designers share design codes. +{points} points!")
                else:
                    st.error(f"Not quite! The answer was {st.session_state.current_designer}. +0 points")
                
                st.rerun()

# Practice Mode
elif st.session_state.game_mode == "practice":
    # Get daily images to exclude
    daily_images_dict = {}
    for designer, image_path in select_daily_images():
        if designer not in daily_images_dict:
            daily_images_dict[designer] = []
        daily_images_dict[designer].append(image_path)
    
    # Sidebar
    with st.sidebar:
        st.header("Practice Mode")
        st.metric("Total Points", st.session_state.score)
        st.metric("Rounds Played", st.session_state.round)
        
        st.divider()
        
        st.subheader("How Scoring Works")
        st.write("🎯 **Correct:** 10 points")
        st.write("✨ **Close:** 1-4 points")
        st.write("❌ **Wrong:** 0 points")
        
        if st.button("Reset Score"):
            st.session_state.score = 0
            st.session_state.round = 0
            st.rerun()
        
        if st.button("Back to Menu"):
            st.session_state.game_mode = None
            st.rerun()
    
    # Get new image if needed
    if st.session_state.current_image is None or st.session_state.answered:
        if st.session_state.answered:
            st.session_state.round += 1
            st.session_state.answered = False
        
        designer, image = get_random_image_practice(daily_images_dict)
        st.session_state.current_designer = designer
        st.session_state.current_image = image
    
    if st.session_state.current_image:
        # Display image (smaller size)
        st.image(str(st.session_state.current_image), width=350)
        
        st.write("### Who designed this look?")
        
        guess = st.selectbox(
            "Select a designer:",
            ["Select..."] + list(DESIGNERS.keys()),
            key="practice_guess"
        )
        
        if st.button("Submit Guess", type="primary", disabled=(guess == "Select...")):
            points = calculate_score(st.session_state.current_designer, guess)
            st.session_state.score += points
            st.session_state.answered = True
            
            if points == 10:
                st.balloons()
                st.success(f"🎉 Perfect! +{points} points!")
            elif points > 0:
                st.info(f"✨ Close! These designers share design codes. +{points} points!")
            else:
                st.error(f"Not quite! The answer was {st.session_state.current_designer}. +0 points")
            
            if st.button("Next Round →", type="primary"):
                st.rerun()
    else:
        st.error("Oops! Couldn't load images. Make sure your image folders are in the 'images' directory.")
