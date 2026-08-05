from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from django.contrib.auth.hashers import make_password

from users.models import Profile, Skill, Message
from projects.models import Project, Tag, Review

DEFAULT_PASSWORD = "devsearch2026"

DEVELOPERS = [
    {
        "username": "sara_mansour",
        "name": "Sara Mansour",
        "email": "sara.mansour@example.com",
        "location": "Cairo, Egypt",
        "short_intro": "Frontend Developer",
        "bio": "I build fast, accessible interfaces with React. Obsessed with clean component design and pixel-perfect UI.",
        "social_github": "https://github.com/sara-mansour",
        "social_linkedin": "https://linkedin.com/in/sara-mansour",
        "skills": [
            ("React", "Building component-driven UIs with hooks and context."),
            ("JavaScript", "ES6+, async patterns, DOM performance."),
            ("CSS", ""),
        ],
    },
    {
        "username": "omar_khaled",
        "name": "Omar Khaled",
        "email": "omar.khaled@example.com",
        "location": "Amman, Jordan",
        "short_intro": "Backend Developer",
        "bio": "Django developer focused on clean APIs, database design, and shipping reliable backend systems.",
        "social_github": "https://github.com/omar-khaled",
        "social_website": "https://omarkhaled.dev",
        "skills": [
            ("Django", "REST APIs, ORM optimization, auth systems."),
            ("Python", ""),
            ("PostgreSQL", "Query optimization and schema design."),
        ],
    },
]

PROJECTS = [
    {
        "owner": "sara_mansour",
        "title": "Portfolio Showcase",
        "description": "A responsive personal portfolio built with React and Framer Motion, with a CMS-driven project list and dark mode support.",
        "demo_link": "https://sara-portfolio.demo.dev",
        "source_link": "https://github.com/sara-mansour/portfolio-showcase",
        "tags": ["React", "JavaScript"],
    },
    {
        "owner": "sara_mansour",
        "title": "Recipe Finder App",
        "description": "Search recipes by ingredients you already have. Consumes a public recipes API and caches results client-side.",
        "demo_link": "https://recipe-finder.demo.dev",
        "source_link": "https://github.com/sara-mansour/recipe-finder",
        "tags": ["React", "API"],
    },
    {
        "owner": "omar_khaled",
        "title": "Task Manager API",
        "description": "A Django REST Framework API for team task management with role-based permissions and webhook notifications.",
        "demo_link": "",
        "source_link": "https://github.com/omar-khaled/task-manager-api",
        "tags": ["Django", "Python", "API"],
    },
    {
        "owner": "omar_khaled",
        "title": "Blog Engine",
        "description": "A minimal, fast blog engine built on Django with markdown support, tagging, and full-text search on Postgres.",
        "demo_link": "https://blogengine.demo.dev",
        "source_link": "https://github.com/omar-khaled/blog-engine",
        "tags": ["Django", "PostgreSQL"],
    },
]

# (project_title, reviewer_username, vote, comment)
REVIEWS = [
    ("Portfolio Showcase", "omar_khaled", "up", "Really clean layout, and the dark mode transition is smooth."),
    ("Recipe Finder App", "omar_khaled", "up", "Handy little app, the ingredient search actually works well."),
    ("Task Manager API", "sara_mansour", "up", "Solid API design, permissions model is well thought out."),
    ("Blog Engine", "sara_mansour", "down", "Search is fast, but could use more docs on the tagging API."),
]

# (sender_username, recipient_username, subject, body)
MESSAGES = [
    ("omar_khaled", "sara_mansour", "Collaboration on a dashboard project?",
     "Hey Sara, I liked your portfolio work. I'm thinking about adding a dashboard UI to one of my APIs — interested in teaming up?"),
]


class Command(BaseCommand):
    help = "Seed the database with 2 realistic demo developers, 2 projects each, reviews and a message."

    def handle(self, *args, **options):
        profiles_by_username = {}

        for dev in DEVELOPERS:
            user, created = User.objects.get_or_create(
                username=dev["username"],
                defaults={
                    "email": dev["email"],
                    "first_name": dev["name"].split(" ")[0],
                    "password": make_password(DEFAULT_PASSWORD),
                },
            )
            if created:
                self.stdout.write(f'Created user: {dev["username"]}')

            profile = user.profile
            profile.name = dev["name"]
            profile.email = dev["email"]
            profile.username = dev["username"]
            profile.location = dev["location"]
            profile.short_intro = dev["short_intro"]
            profile.bio = dev["bio"]
            profile.social_github = dev.get("social_github", "")
            profile.social_twitter = dev.get("social_twitter", "")
            profile.social_linkedin = dev.get("social_linkedin", "")
            profile.social_website = dev.get("social_website", "")
            profile.save()

            for skill_name, skill_desc in dev["skills"]:
                Skill.objects.get_or_create(
                    owner=profile,
                    name=skill_name,
                    defaults={"description": skill_desc},
                )

            profiles_by_username[dev["username"]] = profile

        self.stdout.write(self.style.SUCCESS(f"Seeded {len(DEVELOPERS)} developer profiles."))

        tags_by_name = {}

        def get_tag(name):
            if name not in tags_by_name:
                tag, _ = Tag.objects.get_or_create(name=name)
                tags_by_name[name] = tag
            return tags_by_name[name]

        projects_by_title = {}

        for proj in PROJECTS:
            owner = profiles_by_username[proj["owner"]]
            project, created = Project.objects.get_or_create(
                title=proj["title"],
                owner=owner,
                defaults={
                    "description": proj["description"],
                    "demo_link": proj["demo_link"],
                    "source_link": proj["source_link"],
                },
            )
            if created:
                project.tags.set([get_tag(name) for name in proj["tags"]])
                self.stdout.write(f'Created project: {proj["title"]}')

            projects_by_title[proj["title"]] = project

        self.stdout.write(self.style.SUCCESS(f"Seeded {len(PROJECTS)} projects."))

        review_count = 0
        for title, reviewer_username, vote, body in REVIEWS:
            project = projects_by_title.get(title)
            reviewer = profiles_by_username.get(reviewer_username)
            if not project or not reviewer or project.owner_id == reviewer.id:
                continue
            _, created = Review.objects.get_or_create(
                project=project,
                owner=reviewer,
                defaults={"value": vote, "body": body},
            )
            if created:
                review_count += 1

        self.stdout.write(self.style.SUCCESS(f"Seeded {review_count} reviews."))

        message_count = 0
        for sender_username, recipient_username, subject, body in MESSAGES:
            sender = profiles_by_username[sender_username]
            recipient = profiles_by_username[recipient_username]
            _, created = Message.objects.get_or_create(
                sender=sender,
                recipient=recipient,
                subject=subject,
                defaults={
                    "name": sender.name,
                    "email": sender.email,
                    "body": body,
                },
            )
            if created:
                message_count += 1

        self.stdout.write(self.style.SUCCESS(f"Seeded {message_count} messages."))
        self.stdout.write(self.style.SUCCESS(
            f'Done. All seeded users share the password "{DEFAULT_PASSWORD}".'
        ))
