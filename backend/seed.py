#!/usr/bin/env python3
"""
Seed script - creates demo users and projects for testing.
Run: python seed.py
"""
import sys
import os
sys.path.insert(0, os.path.dirname(__file__))

from app.core.database import engine, Base, SessionLocal
import app.models  # noqa
from app.core.security import hash_password
from app.models.user import User
from app.models.project import Project, ProjectSettings, ProjectStatus, VideoDuration, VideoPlatform
from app.models.script import Script
from app.models.scene import Scene


def seed():
    print("Creating database tables...")
    Base.metadata.create_all(bind=engine)

    db = SessionLocal()
    try:
        # Clean existing demo data
        demo = db.query(User).filter(User.email == "demo@aivideo.com").first()
        if demo:
            db.delete(demo)
            db.commit()

        print("Creating demo user...")
        user = User(
            email="demo@aivideo.com",
            username="demoadmin",
            hashed_password=hash_password("demo1234"),
            full_name="Demo User",
            is_active=True,
        )
        db.add(user)
        db.flush()

        # Create sample projects
        projects_data = [
            {
                "title": "Real Estate Listing - Luxury Condo",
                "topic": "Modern luxury condo in downtown with stunning city views and premium amenities",
                "settings": {
                    "target_audience": "luxury home buyers",
                    "tone": "sophisticated",
                    "niche": "real estate",
                    "duration": VideoDuration.SHORT,
                    "platform": VideoPlatform.REELS,
                    "visual_style": "luxury cinematic",
                    "voice_style": "authoritative",
                    "subtitle_style": "elegant",
                    "cta": "DM us for a private showing today!",
                },
                "status": ProjectStatus.REVIEW,
                "script": {
                    "title_hook": "This downtown condo will BLOW your mind...",
                    "full_script": "[SCENE 1]\nStep into luxury living in the heart of downtown.\n\n[SCENE 2]\nFloor-to-ceiling windows with breathtaking city views.\n\n[SCENE 3]\nDM us now for your exclusive private tour!",
                    "voiceover_text": "Step into luxury living in the heart of downtown. Floor-to-ceiling windows. Premium amenities. DM us now for your exclusive private tour!",
                    "subtitle_text": "LUXURY LIVING | CITY VIEWS | PREMIUM AMENITIES",
                    "cta_line": "DM us for a private showing today!",
                },
                "scenes": [
                    {"order_index": 0, "narration_line": "Step into luxury living in the heart of downtown.", "on_screen_text": "LUXURY LIVING", "visual_prompt": "Modern luxury condo lobby, marble floors, dramatic lighting, vertical 9:16", "estimated_duration": 5.0, "transition_type": "fade"},
                    {"order_index": 1, "narration_line": "Floor-to-ceiling windows with breathtaking city views.", "on_screen_text": "CITY VIEWS", "visual_prompt": "Floor-to-ceiling windows, city skyline at dusk, luxury interior, 9:16", "estimated_duration": 5.0, "transition_type": "slide"},
                    {"order_index": 2, "narration_line": "DM us now for your exclusive private tour!", "on_screen_text": "DM FOR A TOUR", "visual_prompt": "Luxury amenities montage, pool, gym, rooftop, cinematic 9:16", "estimated_duration": 5.0, "transition_type": "cut"},
                ],
            },
            {
                "title": "Gym Promo - Summer Transformation",
                "topic": "Summer body transformation program at FitForge Gym - 8 week challenge",
                "settings": {
                    "target_audience": "fitness enthusiasts aged 18-35",
                    "tone": "energetic",
                    "niche": "fitness",
                    "duration": VideoDuration.MEDIUM,
                    "platform": VideoPlatform.TIKTOK,
                    "visual_style": "high energy",
                    "voice_style": "energetic",
                    "subtitle_style": "bold",
                    "cta": "Sign up now - only 10 spots left!",
                },
                "status": ProjectStatus.DRAFT,
            },
            {
                "title": "Restaurant Special - Truffle Pasta",
                "topic": "New truffle pasta dish at Bella Roma restaurant - limited weekend special",
                "settings": {
                    "target_audience": "food lovers and local diners",
                    "tone": "mouth-watering",
                    "niche": "food & dining",
                    "duration": VideoDuration.SHORT,
                    "platform": VideoPlatform.REELS,
                    "visual_style": "food photography",
                    "voice_style": "friendly",
                    "subtitle_style": "minimal",
                    "cta": "Reserve your table tonight!",
                },
                "status": ProjectStatus.DRAFT,
            },
        ]

        for p_data in projects_data:
            project = Project(
                owner_id=user.id,
                title=p_data["title"],
                topic=p_data["topic"],
                status=p_data["status"],
            )
            db.add(project)
            db.flush()

            ps_data = p_data["settings"]
            ps = ProjectSettings(project_id=project.id, **ps_data)
            db.add(ps)

            if "script" in p_data:
                script = Script(project_id=project.id, **p_data["script"])
                db.add(script)

            if "scenes" in p_data:
                for s_data in p_data["scenes"]:
                    scene = Scene(project_id=project.id, **s_data)
                    db.add(scene)

        db.commit()
        print("\n✅ Seed complete!")
        print("\nDemo credentials:")
        print("  Email:    demo@aivideo.com")
        print("  Password: demo1234")
        print(f"\nCreated {len(projects_data)} demo projects")

    finally:
        db.close()


if __name__ == "__main__":
    seed()
