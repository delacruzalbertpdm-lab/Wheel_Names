"""
Sample data seeder providing 20 realistic participants across departments
so administrators can immediately test simultaneous draws of 3, 4, or 5 players.
"""

import sys
from pathlib import Path
from django.conf import settings
from django.db import transaction
from core.models import Company, Participant, pick_avatar_color


DEFAULT_SAMPLE_COMPANIES = [
    {
        'name': 'TechCorp Solutions',
        'code': 'TCS',
        'color': '#6366F1',
        'description': 'Enterprise Cloud & AI Solutions',
    },
    {
        'name': 'Vertex Innovations',
        'code': 'VI',
        'color': '#06B6D4',
        'description': 'Digital FinTech & Payment Systems',
    },
    {
        'name': 'Starlight Media',
        'code': 'SLM',
        'color': '#EC4899',
        'description': 'Interactive Entertainment & Broadcasting',
    },
    {
        'name': 'Horizon Logistics',
        'code': 'HL',
        'color': '#10B981',
        'description': 'Global Supply Chain & Freight Operations',
    },
]

DEFAULT_SAMPLE_PARTICIPANTS = [
    ("Elena Rostova", "elena.rostova@pulsedraw.io", "Engineering", "TechCorp Solutions"),
    ("Marcus Vance", "marcus.vance@pulsedraw.io", "Product Design", "Vertex Innovations"),
    ("Sophia Chen", "sophia.chen@pulsedraw.io", "Data Science", "TechCorp Solutions"),
    ("Liam O'Connor", "liam.oconnor@pulsedraw.io", "Engineering", "Horizon Logistics"),
    ("Amara Okafor", "amara.okafor@pulsedraw.io", "Marketing", "Starlight Media"),
    ("Noah Takahashi", "noah.takahashi@pulsedraw.io", "Cloud Ops", "TechCorp Solutions"),
    ("Zara Al-Mansoor", "zara.almansoor@pulsedraw.io", "Product Management", "Vertex Innovations"),
    ("Mateo Silva", "mateo.silva@pulsedraw.io", "Customer Success", "Horizon Logistics"),
    ("Chloe Dubois", "chloe.dubois@pulsedraw.io", "Product Design", "Starlight Media"),
    ("Ethan Brooks", "ethan.brooks@pulsedraw.io", "Engineering", "TechCorp Solutions"),
    ("Priya Patel", "priya.patel@pulsedraw.io", "Data Science", "Vertex Innovations"),
    ("Lucas Lindqvist", "lucas.lindqvist@pulsedraw.io", "Security", "Horizon Logistics"),
    ("Hannah Kim", "hannah.kim@pulsedraw.io", "Marketing", "Starlight Media"),
    ("Daniel Morales", "daniel.morales@pulsedraw.io", "Engineering", "TechCorp Solutions"),
    ("Ava Kowalski", "ava.kowalski@pulsedraw.io", "People & Culture", "Vertex Innovations"),
    ("Benjamin Wright", "benjamin.wright@pulsedraw.io", "Finance", "Horizon Logistics"),
    ("Maya Lin", "maya.lin@pulsedraw.io", "Product Management", "TechCorp Solutions"),
    ("Oliver Sterling", "oliver.sterling@pulsedraw.io", "Cloud Ops", "Vertex Innovations"),
    ("Isabella Rossi", "isabella.rossi@pulsedraw.io", "Customer Success", "Starlight Media"),
    ("Samuel Mensah", "samuel.mensah@pulsedraw.io", "Security", "Horizon Logistics"),
]


def seed_sample_participants() -> int:
    """Seeds sample companies and up to 20 sample participants. Returns count created."""
    with transaction.atomic():
        # 1. Seed Companies
        company_map = {}
        for cdata in DEFAULT_SAMPLE_COMPANIES:
            comp, _ = Company.objects.get_or_create(
                name=cdata['name'],
                defaults={
                    'code': cdata['code'],
                    'color': cdata['color'],
                    'description': cdata['description'],
                },
            )
            company_map[cdata['name']] = comp

        # 2. Seed Participants
        existing_names = {
            name.strip().lower()
            for name in Participant.objects.values_list('full_name', flat=True)
        }
        to_create = []
        for full_name, email, department, comp_name in DEFAULT_SAMPLE_PARTICIPANTS:
            if full_name.lower() not in existing_names:
                existing_names.add(full_name.lower())
                to_create.append(
                    Participant(
                        full_name=full_name,
                        company=company_map.get(comp_name),
                        email=email,
                        department=department,
                        avatar_color=pick_avatar_color(full_name),
                        has_attended=True,
                        is_eligible=True,
                    )
                )
        created = Participant.objects.bulk_create(to_create)
        return len(created)


def ensure_initial_seed() -> None:
    """Seeds initial 20 participants once on a fresh non-test database."""
    if 'test' in sys.argv:
        return
    marker_path = Path(settings.BASE_DIR) / '.initial_seeded'
    if marker_path.exists():
        return
    try:
        if Participant.objects.count() == 0:
            seed_sample_participants()
        marker_path.write_text('seeded', encoding='utf-8')
    except Exception:
        pass

