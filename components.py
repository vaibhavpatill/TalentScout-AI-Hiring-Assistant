import streamlit as st

def create_animated_button(label, key, button_type="secondary"):
    """Create animated button with hover effects"""
    button_style = {
        "primary": "background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);",
        "secondary": "background: linear-gradient(90deg, #4facfe 0%, #00f2fe 100%);",
        "success": "background: linear-gradient(90deg, #56ab2f 0%, #a8e6cf 100%);",
        "warning": "background: linear-gradient(90deg, #f093fb 0%, #f5576c 100%);"
    }
    
    st.markdown(f"""
    <style>
    .custom-button-{key} {{
        {button_style.get(button_type, button_style["secondary"])}
        color: white;
        border: none;
        border-radius: 25px;
        padding: 0.75rem 2rem;
        font-weight: 600;
        font-size: 1rem;
        cursor: pointer;
        transition: all 0.3s ease;
        box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
        width: 100%;
        text-align: center;
        text-decoration: none;
        display: inline-block;
    }}
    
    .custom-button-{key}:hover {{
        transform: translateY(-2px);
        box-shadow: 0 4px 8px rgba(0, 0, 0, 0.2);
    }}
    </style>
    """, unsafe_allow_html=True)
    
    return st.button(label, key=key)

def create_skill_tags(skills):
    """Create styled skill tags"""
    if not skills:
        return
    
    skill_list = [skill.strip() for skill in skills.split(',')]
    
    tags_html = ""
    colors = ["#667eea", "#764ba2", "#4facfe", "#00f2fe", "#56ab2f", "#a8e6cf"]
    
    for i, skill in enumerate(skill_list):
        color = colors[i % len(colors)]
        tags_html += f"""
        <span style="
            background: {color};
            color: white;
            padding: 0.3rem 0.8rem;
            border-radius: 20px;
            font-size: 0.9rem;
            font-weight: 500;
            margin: 0.2rem;
            display: inline-block;
            box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
        ">{skill}</span>
        """
    
    st.markdown(f"""
    <div style="margin: 1rem 0;">
        <h4 style="color: #4a5568; margin-bottom: 0.5rem;">🏷️ Tech Stack</h4>
        {tags_html}
    </div>
    """, unsafe_allow_html=True)

def create_stats_card(title, value, icon, color="#667eea"):
    """Create animated statistics card"""
    st.markdown(f"""
    <div style="
        background: white;
        padding: 1.5rem;
        border-radius: 15px;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
        border-left: 4px solid {color};
        margin: 1rem 0;
        transition: transform 0.3s ease;
    " onmouseover="this.style.transform='translateY(-5px)'" onmouseout="this.style.transform='translateY(0)'">
        <div style="display: flex; align-items: center; justify-content: space-between;">
            <div>
                <h3 style="color: {color}; margin: 0; font-size: 2rem; font-weight: 700;">{value}</h3>
                <p style="color: #666; margin: 0.5rem 0 0 0; font-size: 1rem;">{title}</p>
            </div>
            <div style="font-size: 2.5rem; opacity: 0.7;">{icon}</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

def create_loading_animation():
    """Create custom loading animation"""
    st.markdown("""
    <div style="display: flex; justify-content: center; align-items: center; margin: 2rem 0;">
        <div style="
            width: 40px;
            height: 40px;
            border: 4px solid #f3f3f3;
            border-top: 4px solid #667eea;
            border-radius: 50%;
            animation: spin 1s linear infinite;
        "></div>
    </div>
    
    <style>
    @keyframes spin {
        0% { transform: rotate(0deg); }
        100% { transform: rotate(360deg); }
    }
    </style>
    """, unsafe_allow_html=True)