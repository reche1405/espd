import os,  datetime
from promo.app import create_app  # Imports your Flask app instance
from promo.models import db  # Imports your SQLAlchemy instance
from promo.models.service import Service, Category  # Adjust path to your actual Service model
from promo.models.project import Project, Unit  # Adjust path to your actual Project model
from promo.models.area import Area
from promo.models.location import Location
from promo.models.meta import Meta, Page
from promo.models.article import Article
from promo.models.social import Social
from promo.models.list import List, ListItem
from promo.models.policy import Policy


def seed_database():
    print("Initializing database seeding process with slug fields...")
    # 1. Complete dataset with custom URL slugs included
    
    cat_data = [
        {
            "title" : "Foundational",
            "description" : (
                "We clear sites, offer premium plumbing and elecrical work so projects can hit the ground running."
                "Our foundational services are provided in isolation or incorporated in wider projects. "
            )
        },
        {
            "title" : "Structural",
            "description" : (
                "We offer a full range of structural services, ideal for a wide variety of properties."
                "ESPD specializes in both ground-up developments and renovations, with an unparralelled attention to detail."
            )
        },
        {
            "title" : "Decorative",
            "description" : (
                "We offer a full range of structural services, ideal for a wide variety of properties."
                "ESPD specializes in both ground-up developments and renovations, with an unparralelled attention to detail."
            )

        }
    ]
    
    services_data = [
        {
            "title": "Groundworks",
            "trade_title" : "Excavators",
            "category_id" : 1,
            "slug": "groundworks",
            "short_desc": "We engineer stable structural baselines, executing deep excavations and pouring reinforced foundations to eliminate future settlement risks.",
            "desc": (
                "Set the fundamental parameters of your structure with our high-intensity groundworks and concrete division. "
                "We execute deep topographical excavations, install complex subsurface drainage paths, construct robust earth-retaining walls, and pour steel-reinforced concrete ground beams. "
                "Our engineers focus entirely on geotechnically sound preparation to eliminate future settlement risks."
            ),
            "svg" : '<svg fill="currentColor" height="24px" width="24px" version="1.1" id="Icons" xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink"  viewBox="0 0 32 32" xml:space="preserve"><path d="M18,22H6c-2.2,0-4,1.8-4,4s1.8,4,4,4h12c2.2,0,4-1.8,4-4S20.2,22,18,22z M7.9,26.4c0,0.1-0.1,0.2-0.2,0.3 C7.5,26.9,7.3,27,7,27c-0.1,0-0.1,0-0.2,0c-0.1,0-0.1,0-0.2-0.1c-0.1,0-0.1-0.1-0.2-0.1c0,0-0.1-0.1-0.1-0.1 c-0.1-0.1-0.2-0.2-0.2-0.3C6,26.3,6,26.1,6,26c0-0.3,0.1-0.5,0.3-0.7c0,0,0.1-0.1,0.1-0.1c0.1,0,0.1-0.1,0.2-0.1 c0.1,0,0.1,0,0.2-0.1c0.3-0.1,0.7,0,0.9,0.3C7.9,25.5,8,25.7,8,26C8,26.1,8,26.3,7.9,26.4z M12.9,26.4c0,0.1-0.1,0.2-0.2,0.3 c0,0-0.1,0.1-0.2,0.1c0,0-0.1,0.1-0.2,0.1c-0.1,0-0.1,0-0.2,0.1c-0.1,0-0.1,0-0.2,0c-0.3,0-0.5-0.1-0.7-0.3 c-0.1-0.1-0.2-0.2-0.2-0.3c0-0.1-0.1-0.3-0.1-0.4c0-0.3,0.1-0.5,0.3-0.7c0.2-0.2,0.6-0.3,0.9-0.3c0.1,0,0.1,0,0.2,0.1 c0.1,0,0.1,0.1,0.2,0.1c0.1,0,0.1,0.1,0.2,0.1c0,0,0.1,0.1,0.1,0.1c0,0.1,0.1,0.1,0.1,0.2c0,0.1,0,0.1,0.1,0.2c0,0.1,0,0.1,0,0.2 C13,26.1,13,26.3,12.9,26.4z M17.7,26.7c0,0-0.1,0.1-0.2,0.1c0,0-0.1,0.1-0.2,0.1c-0.1,0-0.1,0-0.2,0.1c-0.1,0-0.1,0-0.2,0 c-0.1,0-0.1,0-0.2,0c-0.1,0-0.1,0-0.2-0.1c-0.1,0-0.1-0.1-0.2-0.1c0,0-0.1-0.1-0.1-0.1C16.1,26.5,16,26.3,16,26c0-0.1,0-0.1,0-0.2 c0-0.1,0-0.1,0.1-0.2c0-0.1,0-0.1,0.1-0.2c0-0.1,0.1-0.1,0.1-0.1c0,0,0.1-0.1,0.1-0.1c0.1,0,0.1-0.1,0.2-0.1c0.1,0,0.1,0,0.2-0.1 c0.1,0,0.3,0,0.4,0c0.1,0,0.1,0,0.2,0.1c0.1,0,0.1,0.1,0.2,0.1c0.1,0,0.1,0.1,0.2,0.1c0,0,0.1,0.1,0.1,0.1c0,0.1,0.1,0.1,0.1,0.2 c0,0.1,0,0.1,0.1,0.2c0,0.1,0,0.1,0,0.2C18,26.3,17.9,26.5,17.7,26.7z"/><path d="M30,14c0-0.1,0-0.2-0.1-0.3c0,0,0,0,0,0l-5-11C24.7,2.2,24.4,2,24,2h-3c0,0,0,0,0,0h-4c-0.2,0-0.3,0-0.5,0.1 c0,0-0.1,0-0.1,0.1c0,0,0,0,0,0v0c-0.1,0.1-0.2,0.1-0.2,0.2l-6,8c0,0.1-0.1,0.1-0.1,0.2c0,0,0,0,0,0.1c0,0.1-0.1,0.2-0.1,0.3 c0,0,0,0,0,0v4H8c-2.8,0-5,2.2-5,5c0,0.6,0.4,1,1,1h15c0.6,0,1-0.4,1-1v-4c0-0.1,0-0.2-0.1-0.4c0,0,0-0.1-0.1-0.1 c0-0.1,0-0.1-0.1-0.2l-3.7-4.6L17.8,4h2.6L25,14.1l-2,0.6V14c0-0.6-0.4-1-1-1s-1,0.4-1,1v2c0,0,0,0,0,0.1c0,0.1,0,0.1,0,0.2 c0,0.1,0.1,0.2,0.1,0.3c0,0,0,0.1,0,0.1l1.1,1.7c0.7,1.1,2,1.8,3.3,1.8c1.9,0,3.5-1.3,3.9-3.2l0.5-2.6C30,14.1,30,14.1,30,14 C30,14,30,14,30,14z M12,12h2.5l2.4,3h-0.4c-0.8,0-1.6-0.5-2-1.4c-0.2-0.4-0.5-0.6-0.9-0.6H12V12z M14.8,7.6L14.2,10H13L14.8,7.6z  M22.6,4h0.8l4.3,9.4l-0.7,0.2L22.6,4z"/></svg>',
            "benefits_list": [
                "Provides an unyielding, geotechnically verified structural footprint.",
                "Diverts destructive surface stormwater safely away from foundations.",
                "Prevents dangerous structural shifting or uneven building settlement.",
                "Creates perfect structural datums for subsequent frame trades.",
                "Excellent sub-base preparation for roads, paths, and slabs."
            ]
        },
        {
            "title": "Bricklaying",
            "trade_title" : "Bricklayers",
            "category_id" : 2,
            "slug": "bricklaying",
            "short_desc": "We build high-capacity load-bearing envelopes and hand-dress premium facades to secure the physical durability of your building asset.",
            "desc": (
                "Establish solid building parameters with our specialist bricklaying and structural masonry solutions. "
                "We construct load-bearing exterior brick envelopes, internal blockwork acoustic partitions, retaining earth walls, and elegant natural stone features. "
                "Our bricklayers focus heavily on meticulous alignment, structurally verified mortar mixes, and seamless historical pointing matching."
            ),
            "svg" : '<svg fill="currentColor" height="24px" width="24px" version="1.1" id="bricklaying-icon" xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink"  viewBox="0 0 32 32" xml:space="preserve"><g><path d="M9,19v-4c0-0.6-0.4-1-1-1H1c-0.6,0-1,0.4-1,1v4c0,0.6,0.4,1,1,1h7C8.6,20,9,19.6,9,19z"/><path d="M31,14h-7c-0.6,0-1,0.4-1,1v4c0,0.6,0.4,1,1,1h7c0.6,0,1-0.4,1-1v-4C32,14.4,31.6,14,31,14z"/><path d="M12,14c-0.6,0-1,0.4-1,1v4c0,0.6,0.4,1,1,1h8c0.6,0,1-0.4,1-1v-4c0-0.6-0.4-1-1-1H12z"/><path d="M6,12h8c0.6,0,1-0.4,1-1V7c0-0.6-0.4-1-1-1H6C5.4,6,5,6.4,5,7v4C5,11.6,5.4,12,6,12z"/><path d="M18,12h8c0.6,0,1-0.4,1-1V7c0-0.6-0.4-1-1-1h-8c-0.6,0-1,0.4-1,1v4C17,11.6,17.4,12,18,12z"/><path d="M14,22H6c-0.6,0-1,0.4-1,1v4c0,0.6,0.4,1,1,1h8c0.6,0,1-0.4,1-1v-4C15,22.4,14.6,22,14,22z"/><path d="M26,22h-8c-0.6,0-1,0.4-1,1v4c0,0.6,0.4,1,1,1h8c0.6,0,1-0.4,1-1v-4C27,22.4,26.6,22,26,22z"/></g></svg>',
            "benefits_list": [
                "Maximum load-bearing capacities for multi-story additions.",
                "Outstanding built-in fire-resistance characteristics.",
                "Virtually zero long-term degradation or maintenance costs.",
                "Superior thermal mass attributes for climate regulation.",
                "Excellent acoustic dampening between adjacent spaces."
            ]
        },
        {
            "title": "Carpentry",
            "trade_title" : "Carpenters",
            "category_id" : 2,
            "slug": "carpentry",
            "short_desc": "We erect precision structural timber frameworks, configure complex heavy formwork, and install bespoke millwork to optimize internal space layouts.",
            "desc": (
                "From structural skeletal frames to high-end architectural finishes, our carpentry services cover all timber requirements. "
                "We execute first-fix roofing frameworks, heavy concrete shuttering formwork, and precise window/door installations. "
                "Our joiners also craft premium second-fix details including skirting, bespoke fitted cabinetry, and high-end millwork pieces."
            ),
            "svg" : '<svg fill="currentColor" height="24px" width="24px" version="1.1" id="groundworks-icon" xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 32 32" xml:space="preserve"><path d="M31,22.9h-1.9c0.3-2.1,0.3-4.1-0.1-6.1c-0.1-0.3-0.3-0.6-0.6-0.7c-0.3-0.1-0.6-0.1-0.9,0l-0.6,0.4c-0.7-1.9-1.8-3.7-3.2-5.2 c-0.2-0.2-0.5-0.4-0.8-0.3c-0.3,0-0.6,0.2-0.8,0.5l-0.4,0.6c-1.6-1.3-3.4-2.3-5.4-3C16,9,15.7,9.1,15.4,9.3C15.2,9.5,15,9.8,15,10.1 v0.7c-2.1-0.3-4.1-0.3-6.1,0.1c-0.3,0.1-0.6,0.3-0.7,0.6s-0.1,0.6,0,0.9l0.4,0.6c-1.9,0.7-3.7,1.8-5.2,3.2C3.1,16.5,3,16.8,3,17.1 c0,0.3,0.2,0.6,0.5,0.8l0.6,0.4c-1.2,1.4-2,3-2.7,4.7H1c-0.6,0-1,0.4-1,1s0.4,1,1,1h1.2h5.8h16.2h3.8H31c0.6,0,1-0.4,1-1 S31.6,22.9,31,22.9z M19,22.9c0-1.6-1.3-2.9-3-2.9s-3,1.3-3,2.9H7c0.5-4.5,4.4-8.1,9-8.1s8.5,3.5,9,8.1H19z"/></svg>',
            "benefits_list": [
                "Structural precision for perfectly plumb walls and roofs.",
                "Bespoke, custom-tailored storage and design layout options.",
                "Utilizes premium timber species for lasting aesthetic beauty.",
                "Increases the luxurious feel and value of interior spaces.",
                "Seamless integration with electrical and plumbing access pathways."
            ]
        },
        {
            "title": "Roofing",
            "trade_title" : "Roofers",
            "category_id" : 2,
            "slug": "roofing",
            "short_desc": "We seal the entire building envelope against harsh elements, deploying multi-layer waterproofing barriers to eliminate water damage vectors.",
            "desc": (
                "Protect your asset from the elements with our comprehensive roofing and external envelope services. "
                "We specialize in full structural roof installations, localized leak repairs, tile replacements, flat-roof GRP systems, and advanced below-grade basement tanking. "
                "Our team deploys cutting-edge weather protection wrappers and liquid membranes to keep your entire asset completely dry."
            ),
            "svg" : '<svg fill="currentColor" height="24px" width="24px" version="1.1" id="groundworks-icon" xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink"  viewBox="0 0 32 32" xml:space="preserve"><g><path d="M29,19h-4.5c-0.3,0-0.5-0.1-0.7-0.3L16,10.5l-7.8,8.2C8,18.9,7.8,19,7.5,19H3c-0.4,0-0.8-0.2-0.9-0.6 C1.9,18,2,17.6,2.3,17.3l13-14c0.4-0.4,1.1-0.4,1.5,0l13,14c0.3,0.3,0.3,0.7,0.2,1.1C29.8,18.8,29.4,19,29,19z"/></g><path d="M24.5,21c-0.8,0-1.6-0.3-2.2-0.9L16,13.4l-6.3,6.7C9.1,20.7,8.3,21,7.5,21H6v7c0,0.6,0.4,1,1,1h18c0.6,0,1-0.4,1-1v-7H24.5z"/></svg>',
            "benefits_list": [
                "Guarantees total weatherproofing against harsh elements.",
                "Prevents expensive timber rot and internal structural damage.",
                "Improves roof insulation to lock in building heat.",
                "Prevents catastrophic basement flooding and damp ingress.",
                "Saves thousands in structural water damage restorations."
            ]
        },
        {
            "title": "Drywall & Partitioning",
            "trade_title" : "Drywall installers",
            "category_id" : 2,
            "slug": "drywall-and-partitioning",
            "short_desc": "We isolate internal thermal and acoustic pathways, assembling specialized fire-rated partitions to maximize room-to-room containment.",
            "desc": (
                "Craft interior space plans with our high-speed drywall and ceiling installation workflows. "
                "We erect heavy-duty metal stud frame networks, hang specialized fire/moisture drywall boards, and lay down extensive high-performance acoustic and thermal insulation batts. "
                "Our tapers and jointers finish with flawless joint sanding, ensuring surfaces are ready for fast decorating."
            ),
            "svg" : '<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="lucide lucide-brick-wall-icon lucide-brick-wall"><rect width="18" height="18" x="3" y="3" rx="2"/><path d="M12 9v6"/><path d="M16 15v6"/><path d="M16 3v6"/><path d="M3 15h18"/><path d="M3 9h18"/><path d="M8 15v6"/><path d="M8 3v6"/></svg>',
            "benefits_list": [
                "Rapid internal room configuration and layout adjustments.",
                "Enforces strict fire-retardant barriers between rooms.",
                "Traps internal ambient heat to cut structural energy waste.",
                "Creates flat, uniform surfaces free from structural buckling.",
                "Conceals ugly electrical feeds and mechanical ventilation lines."
            ]
        },
        {
            "title": "Plastering",
            "trade_title" : "Plasterers",
            "category_id" : 2,
            "slug": "plastering",
            "short_desc": "We flatten and restore damaged structural substrates, applying crisp skim coats and external render to establish ideal paint-ready surfaces.",
            "desc": (
                "Achieve flat, flawless, and highly durable surfaces with our professional plastering and rendering services. "
                "We handle premium internal skimming, crisp dry-lining installations, and intensive surface restorations. "
                "For exterior envelopes, our high-grade rendering shields your masonry from weather damage while modernizing your property's exterior aesthetic."
            ),
            "svg" : '<svg fill="currentColor" height="24px" width="24px" version="1.1" id="groundworks-icon" xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink"  viewBox="0 0 32 32" xml:space="preserve"><path d="M28.4,3.6c-0.7-0.7-1.6-0.9-2.5-0.8h0l-14,2.7C10.6,5.8,9.6,6.7,9.2,8c-0.4,1.2-0.1,2.5,0.8,3.4l4.6,4.6l-0.9,0.9l-0.8-0.8 c-0.4-0.4-1-0.4-1.4-0.1l-7.6,6.4c-0.9,0.7-1.4,1.8-1.4,2.9c0,1.1,0.4,2.2,1.2,3c0.8,0.8,1.8,1.2,2.9,1.2c0.1,0,0.1,0,0.2,0 c1.1,0,2.2-0.6,2.9-1.4l6.4-7.6c0.3-0.4,0.3-1-0.1-1.4l-0.8-0.8l0.9-0.9l4.6,4.6c0.7,0.7,1.5,1,2.4,1c0.3,0,0.7-0.1,1-0.2 c1.2-0.4,2.2-1.4,2.4-2.7l2.7-14C29.3,5.2,29,4.3,28.4,3.6z"/></svg>',
            "benefits_list": [
                "Creates perfectly smooth surfaces for seamless painting.",
                "Greatly improves property insulation and thermal efficiency.",
                "Effectively seals out external damp and structural moisture.",
                "Modernizes dated brickwork facades and external walls.",
                "Adds an excellent extra layer of internal acoustic soundproofing."
            ]
        },
        {
            "title": "Electrical Work",
            "trade_title" : "Electricians",
            "category_id" : 1,
            "slug": "electrical-work",
            "short_desc": "We eliminate power and gas hazards, implementing fully certified rewires, modern consumer units, and energy-efficient heating networks.",
            "desc": (
                "Our certified electrical and mechanical services provide complete safety, compliance, and modern functionality for your property infrastructure. "
                "We handle everything from full house rewires and consumer unit upgrades to high-efficiency boiler installations and complex central heating layouts. "
                "Every job is strictly tested and certified to adhere to current safety and building regulations."
            ),
            "svg" : '<svg fill="currentColor" height="24px" width="24px" version="1.1" id="groundworks-icon" xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink"  viewBox="0 0 32 32" xml:space="preserve"> <path d="M29.7,17.3l-13-14c-0.4-0.4-1.1-0.4-1.5,0l-13,14C2,17.6,1.9,18,2.1,18.4C2.2,18.8,2.6,19,3,19h3v9c0,0.6,0.4,1,1,1h7 c0.6,0,1-0.4,1-1s-0.4-1-1-1H8v-8.2c0.1,0,0.2-0.1,0.2-0.2l7.8-8.2l7.8,8.2c0.1,0.1,0.1,0.1,0.2,0.2V27h-5c-1.1,0-2-0.9-2-2 c0,0,0-0.1,0-0.1c1.7-0.4,3-2,3-3.9v-3c0-0.6-0.4-1-1-1v-2c0-0.6-0.4-1-1-1s-1,0.4-1,1v2h-2v-2c0-0.6-0.4-1-1-1s-1,0.4-1,1v2	c-0.6,0-1,0.4-1,1v3c0,1.9,1.3,3.4,3,3.9c0,0,0,0.1,0,0.1c0,2.2,1.8,4,4,4h6c0.6,0,1-0.4,1-1v-9h3c0.4,0,0.8-0.2,0.9-0.6 C30.1,18,30,17.6,29.7,17.3z"/></svg>',
            "benefits_list": [
                "Full regulatory compliance and safety certification.",
                "Eliminates dangerous fire, electrical shock, and leak hazards.",
                "Reduces energy bills with modern, smart control systems and boilers.",
                "Ensures consistent, reliable power delivery and hot water distribution.",
                "Future-proofs your property for high-load modern appliances."
            ]
        },
        {
                    "title": "Plumbing",
                    "trade_title" : "Plumbers",
                    "category_id" : 1,
                    "slug": "plumbing",
                    "short_desc": "We eliminate power and gas hazards, implementing fully certified rewires, modern consumer units, and energy-efficient heating networks.",
                    "desc": (
                        "Our certified electrical and mechanical services provide complete safety, compliance, and modern functionality for your property infrastructure. "
                        "We handle everything from full house rewires and consumer unit upgrades to high-efficiency boiler installations and complex central heating layouts. "
                        "Every job is strictly tested and certified to adhere to current safety and building regulations."
                    ),
                    "svg" : '<svg fill="currentColor" width="24px" height="24px" version="1.1" id="groundworks-icon" xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 32 32" xml:space="preserve"><g id="SVGRepo_bgCarrier" stroke-width="0"></g><g id="SVGRepo_tracerCarrier" stroke-linecap="round" stroke-linejoin="round"></g><g id="SVGRepo_iconCarrier"><!-- Uploaded to: SVG Repo, www.svgrepo.com, Generator: SVG Repo Mixer Tools --> <g> <path d="M18.8,25c-0.5,0.5-0.8,1.2-0.8,2v2c0,0.6,0.4,1,1,1h10c0.6,0,1-0.4,1-1v-2c0-0.8-0.3-1.5-0.8-2H18.8z"></path> <path d="M13.2,7C13.7,6.5,14,5.8,14,5V3c0-0.6-0.4-1-1-1H3C2.4,2,2,2.4,2,3v2c0,0.8,0.3,1.5,0.8,2H13.2z"></path> <path d="M18.7,20h1.1c0.1,0,0.2,0.1,0.2,0.2V23h8v-4c0-3.9-3.1-7-7-7h-2.3c-0.3-0.6-1-1-1.7-1h-2c-0.7,0-1.4,0.4-1.7,1h-1.1 c-0.1,0-0.2-0.1-0.2-0.2V9H4v4c0,3.9,3.1,7,7,7h2.3c0.3,0.6,1,1,1.7,1h2C17.7,21,18.4,20.6,18.7,20z"></path> </g> </g></svg>',
                    "benefits_list": [
                        "Full regulatory compliance and safety certification.",
                        "Eliminates dangerous fire, electrical shock, and leak hazards.",
                        "Reduces energy bills with modern, smart control systems and boilers.",
                        "Ensures consistent, reliable power delivery and hot water distribution.",
                        "Future-proofs your property for high-load modern appliances."
                    ]
                },
                
        
        {
            "title": "Glazing",
            "trade_title" : "Glazers",
            "category_id" : 2,
            "slug": "glazing",
            "short_desc": "We reinforce building frontages and optimize daylight capture, installing high-security double/triple glazing with strict weather seals.",
            "desc": (
                "Maximize natural light capture and thermal performance with our advanced glazing solutions. "
                "We coordinate the safe installation of structural double/triple glazed window frameworks, glass bi-fold entries, robust retail storefront facades, and sprawling multistory curtain walls. "
                "Our glass technicians enforce perfect weatherproofing seals and heavy-duty hardware alignment on every pane."
            ),
            "svg" : '<svg fill="currentColor" height="24px" width="24px" version="1.1" id="groundworks-icon" xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink"  viewBox="0 0 32 32" xml:space="preserve"><g><path d="M17,15h13V3c0-0.6-0.4-1-1-1H17V15z M25.7,5.3c0.4,0.4,0.4,1,0,1.4l-5,5C20.5,11.9,20.3,12,20,12s-0.5-0.1-0.7-0.3 c-0.4-0.4-0.4-1,0-1.4l5-5C24.7,4.9,25.3,4.9,25.7,5.3z M19.3,6.3l1-1c0.4-0.4,1-0.4,1.4,0s0.4,1,0,1.4l-1,1C20.5,7.9,20.3,8,20,8 s-0.5-0.1-0.7-0.3C18.9,7.3,18.9,6.7,19.3,6.3z"/><path d="M15,15V2H3C2.4,2,2,2.4,2,3v12H15z M4.3,6.3l1-1c0.4-0.4,1-0.4,1.4,0s0.4,1,0,1.4l-1,1C5.5,7.9,5.3,8,5,8S4.5,7.9,4.3,7.7 C3.9,7.3,3.9,6.7,4.3,6.3z M4.3,10.3l5-5c0.4-0.4,1-0.4,1.4,0s0.4,1,0,1.4l-5,5C5.5,11.9,5.3,12,5,12s-0.5-0.1-0.7-0.3 C3.9,11.3,3.9,10.7,4.3,10.3z"/><path d="M15,17H2v12c0,0.6,0.4,1,1,1h12V17z M4.3,20.3l1-1c0.4-0.4,1-0.4,1.4,0s0.4,1,0,1.4l-1,1C5.5,21.9,5.3,22,5,22 s-0.5-0.1-0.7-0.3C3.9,21.3,3.9,20.7,4.3,20.3z M5.7,25.7C5.5,25.9,5.3,26,5,26s-0.5-0.1-0.7-0.3c-0.4-0.4-0.4-1,0-1.4l5-5 c0.4-0.4,1-0.4,1.4,0s0.4,1,0,1.4L5.7,25.7z"/><path d="M17,17v13h12c0.6,0,1-0.4,1-1V17H17z M19.3,20.3l1-1c0.4-0.4,1-0.4,1.4,0s0.4,1,0,1.4l-1,1C20.5,21.9,20.3,22,20,22 s-0.5-0.1-0.7-0.3C18.9,21.3,18.9,20.7,19.3,20.3z M25.7,20.7l-5,5C20.5,25.9,20.3,26,20,26s-0.5-0.1-0.7-0.3c-0.4-0.4-0.4-1,0-1.4 l5-5c0.4-0.4,1-0.4,1.4,0S26.1,20.3,25.7,20.7z"/></g></svg>',
            "benefits_list": [
                "Advanced U-value optimization to trap internal ambient heat.",
                "Outstanding noise reduction from bustling urban streets.",
                "Dramatically maximizes natural day-lighting into core rooms.",
                "High-security toughened glass combinations to stop intrusions.",
                "Imparts a highly striking, modern architectural facade appearance."
            ]
        },
        {
            "title": "Floor Tiling",
            "trade_title" : "Floor Tilers",
            "category_id" : 3,
            "slug": "floor-tiling",
            "short_desc": "We level subfloors and seal wet zones, installing precision-aligned hardwood, porcelain, and safety vinyl to handle heavy daily wear.",
            "desc": (
                "Get a professional surface transformation using our comprehensive covering and tiling services. "
                "We carefully analyze subfloor moisture levels, apply self-leveling screeds, and install premium ceramic, porcelain, solid hardwood, or Luxury Vinyl Tiles (LVT). "
                "From geometric layouts to complete wet-room tanking, we guarantee watertight, long-lasting finishes."
            ),
            "svg" : '<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="lucide lucide-inspection-panel-icon lucide-inspection-panel"><rect width="18" height="18" x="3" y="3" rx="2"/></svg>',
            "benefits_list": [
                "Flawlessly level surfaces without squeaks or structural dips.",
                "Highly durable composition designed for punishing foot traffic.",
                "Complete water and moisture resistance for wet zones and bathrooms.",
                "Provides an insulated underfoot barrier that dampens impact sound.",
                "Extremely easy to clean and maintain over time."
            ]
        },
         {
                    "title": "Wall Tiling",
                "trade_title" : "Wall tilers",
                    "category_id" : 3,
                    "slug": "wall-tiling",
                    "short_desc": "We level subfloors and seal wet zones, installing precision-aligned hardwood, porcelain, and safety vinyl to handle heavy daily wear.",
                    "desc": (
                        "Get a professional surface transformation using our comprehensive covering and tiling services. "
                        "We carefully analyze subfloor moisture levels, apply self-leveling screeds, and install premium ceramic, porcelain, solid hardwood, or Luxury Vinyl Tiles (LVT). "
                        "From geometric layouts to complete wet-room tanking, we guarantee watertight, long-lasting finishes."
                    ),
                    "svg" : '<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="lucide lucide-inspection-panel-icon lucide-inspection-panel"><rect width="18" height="18" x="3" y="3" rx="2"/></svg>',
                    "benefits_list": [
                        "Flawlessly level surfaces without squeaks or structural dips.",
                        "Highly durable composition designed for punishing foot traffic.",
                        "Complete water and moisture resistance for wet zones and bathrooms.",
                        "Provides an insulated underfoot barrier that dampens impact sound.",
                        "Extremely easy to clean and maintain over time."
                    ]
                },
        {
            "title": "Painting",
            "trade_title" : "Painters",
            "category_id" : 3,
            "slug": "painting",
            "short_desc": "We resolve substrate defects via power sanding and priming, delivering premium architectural paint and wallpaper coatings.",
            "desc": (
                "Bring your spaces to life with our comprehensive painting and decorating services. "
                "We specialize in meticulous surface preparation—including power sanding, defect filling, and specialized stain-blocking primers—to guarantee a long-lasting finish. "
                "From interior walls and woodwork trim to weather-resistant exterior rendering coatings and professional wallpaper hanging, we use premium materials to achieve a stunning aesthetic."
            ),
            "svg" : '<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="lucide lucide-paint-bucket-icon lucide-paint-bucket"><path d="M11 7 6 2"/><path d="M18.992 12H2.041"/><path d="M21.145 18.38A3.34 3.34 0 0 1 20 16.5a3.3 3.3 0 0 1-1.145 1.88c-.575.46-.855 1.02-.855 1.595A2 2 0 0 0 20 22a2 2 0 0 0 2-2.025c0-.58-.285-1.13-.855-1.595"/><path d="m8.5 4.5 2.148-2.148a1.205 1.205 0 0 1 1.704 0l7.296 7.296a1.205 1.205 0 0 1 0 1.704l-7.592 7.592a3.615 3.615 0 0 1-5.112 0l-3.888-3.888a3.615 3.615 0 0 1 0-5.112L5.67 7.33"/></svg>',
            "benefits_list": [
                "Dramatically improves overall property curb appeal.",
                "Complete color and space customization to your unique taste.",
                "Erases surface wear and tear while protecting structural substrates.",
                "Makes aged living and working environments feel brand new.",
                "Boosts competitive buyer interest when listing on the market."
            ]
        },
         {
                    "title": "Decorating",
                    "trade_title" : "Decorators",
                    "category_id" : 3,
                    "slug": "decorating",
                    "short_desc": "We resolve substrate defects via power sanding and priming, delivering premium architectural paint and wallpaper coatings.",
                    "desc": (
                        "Bring your spaces to life with our comprehensive painting and decorating services. "
                        "We specialize in meticulous surface preparation—including power sanding, defect filling, and specialized stain-blocking primers—to guarantee a long-lasting finish. "
                        "From interior walls and woodwork trim to weather-resistant exterior rendering coatings and professional wallpaper hanging, we use premium materials to achieve a stunning aesthetic."
                    ),
                    "svg" : '<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="lucide lucide-paint-bucket-icon lucide-paint-bucket"><path d="M11 7 6 2"/><path d="M18.992 12H2.041"/><path d="M21.145 18.38A3.34 3.34 0 0 1 20 16.5a3.3 3.3 0 0 1-1.145 1.88c-.575.46-.855 1.02-.855 1.595A2 2 0 0 0 20 22a2 2 0 0 0 2-2.025c0-.58-.285-1.13-.855-1.595"/><path d="m8.5 4.5 2.148-2.148a1.205 1.205 0 0 1 1.704 0l7.296 7.296a1.205 1.205 0 0 1 0 1.704l-7.592 7.592a3.615 3.615 0 0 1-5.112 0l-3.888-3.888a3.615 3.615 0 0 1 0-5.112L5.67 7.33"/></svg>',
                    "benefits_list": [
                        "Dramatically improves overall property curb appeal.",
                        "Complete color and space customization to your unique taste.",
                        "Erases surface wear and tear while protecting structural substrates.",
                        "Makes aged living and working environments feel brand new.",
                        "Boosts competitive buyer interest when listing on the market."
                    ]
                },
        {
            "title": "Site Clearance",
            "trade_title" : "Clearers",
            "category_id" : 1,
            "slug": "site-clearance",
            "short_desc": "We isolate site hazards and fast-track development timelines, executing clean structural strip-outs and certified waste clearance.",
            "desc": (
                "Prepare your site safely and efficiently with our expert demolition and strip-out services. "
                "We orchestrate controlled structural deconstructions, internal commercial strip-outs, and precise site clearance operations. "
                "Our licensed workflows place critical focus on rigorous safety measures, toxic or hazardous material containment, and maximum recycling of structural wreckage."
            ),
            "svg" : '<svg fill="currentColor" height="24px" width="24px" version="1.1" id="groundworks-icon" xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink"  viewBox="0 0 32 32" xml:space="preserve"><path d="M31,25h-0.6l-7.7-8.7c-0.3-0.3-0.7-0.4-1.1-0.3C21.3,16.2,21,16.6,21,17h-2.2l-1.5-7.5c0-0.2-0.1-0.3-0.1-0.5H19 c0.6,0,1-0.4,1-1s-0.4-1-1-1h-4.7H12h-1c-1.7,0-3,1.3-3,3v3H4v-2c0-0.6-0.4-1-1-1s-1,0.4-1,1v2.2c-1.2,0.4-2,1.5-2,2.8v4 c0,0.5,0.1,1,0.3,1.4C0.1,21.9,0,22.4,0,23c0,2.2,1.8,4,4,4s4-1.8,4-4h4c0,2.2,1.8,4,4,4s4-1.8,4-4c0-1-0.4-2-1.1-2.7 c0-0.1,0.1-0.2,0.1-0.3v-1h2v3.6c0,1.2,0.5,2.3,1.3,3.1c0.8,0.8,1.9,1.3,3.1,1.3H30c0,0,0,0,0,0c0,0,0,0,0,0h1c0.6,0,1-0.4,1-1 S31.6,25,31,25z M14.3,9c0.5,0,0.9,0.4,1,0.9l1.3,6.4L13,14.7V9H14.3z M11,9v4.8l-1-0.4V10C10,9.4,10.4,9,11,9z M4,25 c-1.1,0-2-0.9-2-2s0.9-2,2-2s2,0.9,2,2S5.1,25,4,25z M16,25c-1.1,0-2-0.9-2-2s0.9-2,2-2s2,0.9,2,2S17.1,25,16,25z"/></svg>',
            "benefits_list": [
                "Maintains rigorous site safety standards to eliminate risk.",
                "Accelerates follow-on construction schedules via fast clearances.",
                "Guarantees fully legal, documented hazardous waste disposal.",
                "Minimizes dust, vibration, and noise impact on neighbors.",
                "Promotes green building via meticulous material salvaging."
            ]
        },
      
    ]

    projects_data = [
        {
            "title": "Collingwood Bachelor",
            "slug": "collingwood-bachelor",
            "short_desc": "Full-scale interior and exterior renovation of a block of residential flats, transforming dilapidated units into modern, compliant, and highly rentable living spaces.",
            "desc": (
                "This extensive project involved the complete strip-out and modernization of a multi-unit residential building, requiring seamless coordination across all major trades. "
                "The structural phase began with precision bricklaying to repair external masonry and alter internal layouts for a more open, efficient floor plan. "
                
            ),
            "featured": True,
            "type": "Commerical",
            "completed_at" : datetime.date(year=2026, month=2, day=19),
            "units": [
                {
                    "title": "Flat One",
                    "description": "The first of the set of flats, with some extra text here that explains it...",   
                    "slug" : "flat-one"
                },
                {
                    "title": "Flat Two",
                    "description": "The second of the set of flats, with some extra text here that explains it...",   
                    "slug" : "flat-two"

                },
                {
                    "title": "Flat Three",
                    "description": "The third of the set of flats, with some extra text here that explains it...",   
                    "slug" : "flat-three"

                },
                {
                    "title": "Flat Four",
                    "description": "The third of the set of flats, with some extra text here that explains it...",   
                    "slug" : "flat-four"

                },
                {
                    "title": "Flat Five",
                    "description": "The third of the set of flats, with some extra text here that explains it...",   
                    "slug" : "flat-five"

                },
                {
                    "title": "Flat Six",
                    "description": "The third of the set of flats, with some extra text here that explains it...",   
                    "slug" : "flat-six"

                },
                 {
                    "title": "Penthouse",
                    "description": "Overlooking the ... with some other desciption here about the unit.",   
                    "slug" : "penthouse"

                },

            ]
        },
        {
            "title": "Langley Play House Installation",
            "slug": "langley-play-house",
            "short_desc": "Full-scale structural restoration, internal modernization, and extensive environmental landscaping of a traditional agricultural barn and its surrounding acreage.",
            "desc": (
                "This comprehensive project focused on rescuing and transforming a neglected heritage barn while completely rejuvenating the surrounding topography. "
                "The structural phase required extensive bricklaying and masonry stabilization to rebuild collapsing external walls, mend foundational cracking, and reinforce the primary timber frame supports. "
            ),
            "featured": True,
            "type" : "Residential",
            "completed_at" : datetime.date(year=2026, month=10, day=5),
            
        },
        {
            "title": "Polegate Renovation",
            "slug": "polegate-renovation",
            "short_desc": "Complete commercial fit-out, advanced electrical infrastructure installation, and bespoke interior design transformation for a premium late-night entertainment venue in Eastbourne.",
            "desc": (
                "This major commercial project involved turning a vacant seaside footprint into a striking, multi-room nightclub experience requiring cutting-edge technological integration and high-end construction. "
                "The build phase commenced with extensive structural partitioning, acoustic soundproofing, and the erection of custom-built feature bars, VIP booths, and a central, reinforced DJ performance stage. "
            ),
            "featured": True,
            "type": "Residential",
            "completed_at" : datetime.date(year=2026, month=7, day=13),
        },
        {
            "title": "Hampden Park Mezzanine",
            "slug": "hampden-park-mezzanine",
            "short_desc": "Complete commercial fit-out, advanced electrical infrastructure installation, and bespoke interior design transformation for a premium late-night entertainment venue in Eastbourne.",
            "desc": (
                "This major commercial project involved turning a vacant seaside footprint into a striking, multi-room nightclub experience requiring cutting-edge technological integration and high-end construction. "
                "The build phase commenced with extensive structural partitioning, acoustic soundproofing, and the erection of custom-built feature bars, VIP booths, and a central, reinforced DJ performance stage. "
            ),
            "featured": True,
            "type": "Residential",
            "completed_at" : datetime.date(year=2026, month=4, day=8),
        },
        {
            "title": "Seaford Kitchen Installation",
            "slug": "seaford-kitchen",
            "short_desc": "Complete commercial fit-out, advanced electrical infrastructure installation, and bespoke interior design transformation for a premium late-night entertainment venue in Eastbourne.",
            "desc": (
                "This major commercial project involved turning a vacant seaside footprint into a striking, multi-room nightclub experience requiring cutting-edge technological integration and high-end construction. "
                "The build phase commenced with extensive structural partitioning, acoustic soundproofing, and the erection of custom-built feature bars, VIP booths, and a central, reinforced DJ performance stage. "
            ),
            "featured": True,
            "type": "Residential",
            "completed_at" : datetime.date(year=2026, month=5, day=26),

        },
        {
            "title": "Render Stones Cross",
            "slug": "render-stones-cross",
            "short_desc": "Complete commercial fit-out, advanced electrical infrastructure installation, and bespoke interior design transformation for a premium late-night entertainment venue in Eastbourne.",
            "desc": (
                "This major commercial project involved turning a vacant seaside footprint into a striking, multi-room nightclub experience requiring cutting-edge technological integration and high-end construction. "
                "The build phase commenced with extensive structural partitioning, acoustic soundproofing, and the erection of custom-built feature bars, VIP booths, and a central, reinforced DJ performance stage. "
            ),
            "featured": True,
            "type": "Residential",
            "completed_at" : datetime.date(year=2026, month=2, day=11),
        }
    ]

    area_data = [
       
        {
            "title": "Bexhill",
            "short_desc": "A popular coastal town featuring a mix of Victorian properties, 1930s detached homes, modern developments, and seafront apartments. Bexhill attracts retirees, families, and professionals seeking spacious housing, creating strong demand for extensions, renovations, electrical upgrades, and general home improvements."
        },
        {
            "title": "Hastings",
            "short_desc": "A historic seaside town with a diverse housing stock ranging from character-filled cottages and Victorian terraces to modern family homes. Many properties require sympathetic renovations, structural improvements, loft conversions, and modernisation work while preserving period features."
        },
        {
            "title": "Eastbourne",
            "short_desc": "A thriving coastal resort town known for its elegant Victorian and Edwardian homes, family-friendly suburbs, and contemporary housing developments. Homeowners frequently invest in extensions, refurbishments, energy-efficiency upgrades, and bespoke improvements to maximise living space and property value."
        },
        {
            "title": "Brighton",
            "short_desc": "A vibrant city combining Regency townhouses, Victorian terraces, converted flats, and modern apartments. The varied property landscape drives demand for high-specification renovations, structural alterations, apartment refurbishments, loft conversions, and premium residential development projects."
        }
        
    ]

    location_data = [
        {
            "area_title": "Bexhill",
            "slug": "little-common",
            "title": "Little Common",
            "short_description": "A leafy residential suburb featuring detached family homes, bungalows, and quiet cul-de-sacs popular with retirees and growing families.",
            "long_description": "Little Common is a sought-after residential area on the western side of Bexhill, known for spacious detached properties, modern family homes, and well-maintained gardens. Many properties benefit from extensions, loft conversions, kitchen renovations, electrical upgrades, and energy-efficiency improvements."
        },
        {
            "area_title": "Bexhill",
            "slug": "cooden",
            "title": "Cooden",
            "short_description": "An affluent coastal neighbourhood with large detached homes, seaside properties, and exclusive residential developments.",
            "long_description": "Cooden is renowned for its premium coastal housing and attractive residential streets. The area contains substantial detached houses, luxury homes, and properties requiring bespoke extensions, structural alterations, modern electrical systems, and high-end refurbishment work."
        },
        {
            "area_title": "Bexhill",
            "slug": "sidley",
            "title": "Sidley",
            "short_description": "A well-established residential community with a mix of traditional family housing, terraces, and post-war developments.",
            "long_description": "Sidley offers a diverse housing stock ranging from terraced homes to semi-detached family properties. Homeowners frequently invest in property improvements including extensions, rewiring, boiler replacements, plastering, and general modernisation projects."
        },
        {
            "area_title": "Hastings",
            "slug": "old-town",
            "title": "Old Town",
            "short_description": "A historic seaside district characterised by period cottages, listed buildings, and unique coastal properties.",
            "long_description": "Hastings Old Town is rich in character and heritage, featuring centuries-old cottages and period homes. Renovation projects often require specialist building work, sympathetic restorations, electrical upgrades, and structural improvements that preserve the area's historic charm."
        },
        {
            "area_title": "Hastings",
            "slug": "st-leonards-on-sea",
            "title": "St Leonards-on-Sea",
            "short_description": "A vibrant coastal neighbourhood known for elegant Victorian architecture, converted apartments, and family homes.",
            "long_description": "St Leonards-on-Sea combines grand period properties with modern residential developments. Many homes benefit from refurbishment projects, apartment conversions, electrical installations, plastering work, and structural improvements tailored to older buildings."
        },
        {
            "area_title": "Hastings",
            "slug": "ore",
            "title": "Ore",
            "short_description": "A popular residential area offering family housing, modern estates, and a mix of traditional homes.",
            "long_description": "Ore features a broad range of housing styles, from Victorian terraces to contemporary developments. Residents often undertake home improvements such as extensions, garage conversions, upgraded heating systems, and electrical modernisation projects."
        },
        {
            "area_title": "Eastbourne",
            "slug": "meads",
            "title": "Meads",
            "short_description": "An affluent residential area with elegant period homes, seafront properties, and spacious family residences.",
            "long_description": "Meads is one of Eastbourne's most desirable neighbourhoods, featuring large Victorian and Edwardian properties alongside luxury apartments. Property owners frequently commission high-quality renovations, extensions, electrical upgrades, and conservation-focused restoration work."
        },
        {
            "area_title": "Eastbourne",
            "slug": "langney",
            "title": "Langney",
            "short_description": "A growing family-friendly area with modern housing developments, detached homes, and suburban estates.",
            "long_description": "Langney offers a blend of modern family housing and established residential streets. Common projects include kitchen extensions, garage conversions, boiler installations, electrical rewiring, and general home improvement works designed for modern living."
        },
        {
            "area_title": "Eastbourne",
            "slug": "hampden-park",
            "title": "Hampden Park",
            "short_description": "A well-connected suburban neighbourhood with semi-detached houses, family homes, and established residential streets.",
            "long_description": "Hampden Park provides a mix of traditional and modern housing popular with families and professionals. Homeowners regularly invest in loft conversions, rear extensions, electrical upgrades, plastering, and energy-efficiency improvements."
        },
        {
            "area_title": "Brighton",
            "slug": "hove",
            "title": "Hove",
            "short_description": "A desirable coastal area featuring elegant townhouses, seafront apartments, and premium family homes.",
            "long_description": "Hove combines period architecture with modern developments, creating demand for high-specification property improvements. Projects commonly include full refurbishments, structural alterations, electrical installations, and extensions that maximise living space."
        },
        {
            "area_title": "Brighton",
            "slug": "kemptown",
            "title": "Kemptown",
            "short_description": "A vibrant seaside district known for Regency terraces, converted flats, and character-filled townhouses.",
            "long_description": "Kemptown's distinctive period architecture often requires specialist renovation and maintenance work. Property owners regularly undertake electrical upgrades, structural repairs, flat refurbishments, and sympathetic restorations of historic features."
        },
        {
            "area_title": "Brighton",
            "slug": "hanover",
            "title": "Hanover",
            "short_description": "A popular residential neighbourhood with colourful terraced houses and a strong community atmosphere.",
            "long_description": "Hanover is characterised by tightly knit residential streets and traditional Victorian terraces. Typical projects include loft conversions, kitchen extensions, internal remodelling, rewiring, and renovations designed to maximise space in period homes."
        }
    ]
    meta_data = [
        {
            "title": "Welcome to East Sussex Property Developments | Premium Construction & Trade Services",
            "description": "East Sussex Property Developments delivers expert, fully certified construction, electrical, plumbing, plastering, and decorating services across Greater London and the Home Counties.",
            "keywords": "ESPD, construction services, commercial fit-out, home renovations, certified electricians, professional plumbing, plastering contracting, London decorators"
        },
        {
            "title": "Our Portfolio | Commercial Builds & Residential Modernization",
            "description": "Explore our recent trade projects, including historic barn restorations, high-end commercial nightclub builds in Eastbourne, and multi-unit flat renovations.",
            "keywords": "construction portfolio, building case studies, nightclub fit-out Eastbourne, barn restoration, structural brickwork examples, ESPD projects"
        },
        {
            "title": "Our Services | Certified Electrical, Gas, Plumbing & Building",
            "description": "From structural brickwork and flawless plastering to fully certified electrical rewires and comprehensive plumbing, discover our range of premium trade services.",
            "keywords": "accredited electrical engineering, boiler installation, home extensions, plastering rendering, interior decorating, commercial plumbing services"
        },
        {
            "title": "Contact East Sussex Property Developments | Request a Project Consultation",
            "description": "Get in touch with our team today for a comprehensive consultation on your upcoming residential or commercial build across London, Kent, Sussex, and Surrey.",
            "keywords": "contact ESPD, hire builders London, emergency plumbing Sussex, commercial trade quote, request electrical inspection, construction consultation"
        },
        {
            "title": "Areas We Serve | Eastbourne, Hastings, Bexhill, Brighton",
            "description": "Looking for reliable tradesmen in Eastbourne and the surrounding areas? East Sussex Property Developments provides expert electrical, plumbing, gas, building, and decorating services straight to your doorstep. Check our coverage map and see if we serve your postcode today.",
            "keywords": "ESPD areas covered, ESPD trade services, local plumbers, emergency electrician, builders near me, property maintenance Sussex, multi-trade company Eastbourne, gas engineers near me, local decorators, garden maintenance coverage area"
        },
        {
            "title": "The ESPD Blog | Thoughts & Musings from The ESPD Team",
            "description": "Get expert home maintenance advice, seasonal property tips, and trade insights from the pros at East Sussex Property Developments. Learn how to care for your plumbing, electrics, heating, and garden with our practical guides.",
            "keywords": "East Sussex Property Developments blog, home maintenance tips, trade insights Eastbourne, DIY property advice, plumbing guides, electrical safety tips, renovation advice, seasonal garden maintenance, local building advice, ESPD news"
        },
    ]

    page_data = [
        {
            "title": "TRUSTED BUILDERS ACROSS THE SOUTHEAST",
            "tag": "Home",
            "subtitle" : (
                "East Sussex Property Developments unifies the full spectrum of trades under one master standard of management."
            )
              
        },
        {
            "title": "Our Portfolio",
            "tag" : "Projects",
            "subtitle": (
                "A curated showcase of recent projects, highlighting our expertise and the impact we deliver for our clients."
            )

        },
        {
            "title" : "Our Services",
            "tag": "Services",
            "subtitle" : (
                "Professional electric, plumbing, gas, building, and landscaping services delivered by skilled local tradespeople."
            )
        },
        {
            "title" : "Contact Us",
            "tag": "Contact",

            "subtitle" : (
                "Ready to start your next project or need a quick repair? Get in touch today for a free, no-obligation quote."
            )
        },
        {
            "title" : "Our Coverage",
            "tag": "Areas",

            "subtitle" : (
                "Proudly delivering professional trade services to homes and businesses across the South East and the surrounding communities."
            )
        },
         {
            "title" : "Our Blog",
            "tag": "Blog",

            "subtitle" : (
                "Proudly delivering professional trade services to homes and businesses across the South East and the surrounding communities."
            )
        },
    ]
    
    article_data = [
        {
            "title" : "How to spot a cowboy tradesman",
            "slug" : "how-to-spot-a-cowboy-tradesman",
            "subtitle" : "When you're looking for a tradesman, you don't want to be stuck with a cowboy, top tips on how to avoid!",
            "abstract" : "When looking for a new builder, plumber, electrician, or plumber, it can be hard to seperate the good from the bad. Here are 10 top tips to avoid a costly choise mistake.",
            "body_one" : f"""
                    <h1>How to Spot a Cowboy Tradesman</h1>
                    <p class="py-1">If you’re in Eastbourne or anywhere in the South East of England, hiring a reliable tradesman is crucial. Whether you need a plumber, electrician, or builder, the last thing you want is to fall victim to a cowboy tradesman—someone who cuts corners, overcharges, or simply doesn’t deliver. But how can you tell the difference between a trustworthy professional and a cowboy? Let’s dive into some key signs to watch out for, so you can protect your home and your wallet.</p>

                    <h2>What Exactly Is a Cowboy Tradesman?</h2>
                    <p class="py-1">Before we jump into the warning signs, it’s worth clarifying. A cowboy tradesman is not just someone who’s a bit rough around the edges or inexperienced; they’re often unscrupulous, unreliable, and sometimes downright dishonest. They might offer a tempting low quote, but the quality of their work, materials, or customer service leaves a lot to be desired. In the worst cases, they might disappear mid-job or cause more damage than they fix.</p>

                    <h2>Spotting the Red Flags</h2>
                    <p class="py-1">Here are some classic warning signs that you might be dealing with a cowboy tradesman:</p>
                    <ul>
                        <li>Unusually Low Quotes: If a quote sounds too good to be true, it probably is. Cowboy tradesmen often undercut the market to win jobs but then inflate costs with hidden extras or use cheap materials.</li>
                        <li>No Written Contract or Receipt: Always ask for a written quote and a receipt. Cowboys tend to avoid paperwork to dodge accountability.</li>
                        <li>Demanding Full Payment Upfront: Legitimate tradesmen usually ask for a deposit but never the full amount before work starts.</li>
                        <li>Lack of References or Reviews: If they can’t provide previous customer testimonials or have no verifiable online presence, be cautious.</li>
                        <li>Unmarked Vehicles or No ID: Genuine professionals often have branded vehicles and identification badges.</li>
                        <li>Pressure to Start Immediately: Cowboys may push you to make quick decisions or start work without proper planning or permits.</li>
                       
                        <li>Poor Communication: If they’re difficult to contact, don’t return calls, or are vague about timelines, it’s a sign of trouble.</li>
                    </ul>
                    <h2>How to Protect Yourself</h2>
                    <p class="py-1">Now that you know the signs, here are some steps you can take to avoid cowboy tradespeople:</p>
                    <ul>
                        <li>Do Your Homework: Check online reviews, ask friends and neighbours for recommendations, and verify credentials.</li>
                        <li>Get Multiple Quotes: Comparing at least three quotes helps you understand the going rate and spot suspiciously low bids.</li>
                        <li>Ask for Written Estimates and Contracts: Everything should be clear and agreed upon in writing before work begins.</li>
                        <li>Check Insurance and Certifications: Make sure your tradesman is insured and holds any required licences for the job.</li>
                        <li>Trust Your Gut: If something feels off, don’t be afraid to walk away.</li>
                    </ul>
                    Why It Pays to Choose Local and Reputable
                    <p class="py-1">In Eastbourne and the South East, there are plenty of skilled, trustworthy tradespeople who take pride in their work. Choosing someone local not only supports your community but also means they have a reputation to uphold nearby. Plus, they’re more likely to respond promptly and stand behind their work.</p>

                    <p class="py-1">Don’t let cowboy tradesmen spoil your home improvement projects. By staying alert, asking the right questions, and trusting reputable professionals, you can enjoy peace of mind and results that last.</p>

                    <p class="py-1">Next week, we’ll share tips on what questions to ask before hiring any tradesperson—stay tuned!</p>

                    <p class="py-1">Thanks for reading, and here’s to smooth, stress-free projects in Eastbourne and beyond!</p>
            """,
            "author" : "Fred Durst",
            "published_date" : datetime.date(datetime.datetime.now().year, datetime.datetime.now().month, datetime.datetime.now().day),
            "blog_form" : "article-short",

            
        },
        {
            "title" : "Five igns your boiler is about to fail",
            "slug" : "five-signs-your-boiler-is-about-to-fail",
            "subtitle" : "Don't wait for a winter freeze to find out your boiler is broken, watch for these early warning signs!",
            "abstract" : "A broken boiler can be a costly emergency. Recognizing early symptoms like strange noises or dropping pressure can save you thousands in repairs.",
            "body_one" : """
                <h1>5 Signs Your Boiler Is About to Fail</h1>

                <p class="py-1">There’s nothing quite like the sudden chill of a cold shower or a frosty home to remind you that your boiler might be on its last legs. Boilers work hard, quietly powering our warmth and comfort, so when they start to falter, it’s often unexpected—and inconvenient. But if you know what signs to watch for, you can catch problems early and avoid a full breakdown when you least expect it.</p>

                <p class="py-1">Here are the five key signs that your boiler might be about to fail—and what you can do about it.</p>

                <h2>1. Strange Noises</h2>
                <p class="py-1">When your boiler starts making unusual sounds like banging, whistling, or gurgling, it’s a clear red flag. These noises can indicate trapped air, corrosion, or limescale buildup inside the system. While a bit of noise here and there might seem harmless, persistent strange sounds often signal that your boiler is struggling and needs a professional check-up.</p>

                <h2>2. Water Leaks</h2>
                <p class="py-1">Leaks around your boiler or radiators are never a good sign. They can point to corrosion, cracked components, or faulty valves. Even a small drip can lead to bigger problems over time, such as water damage or a total system failure. If you spot puddles or dampness near your boiler, it’s time to call in a technician without delay.</p>

                <h2>3. Inconsistent Heating or Hot Water</h2>
                <p class="py-1">If you notice that some rooms are colder than others or the hot water supply is patchy, your boiler could be struggling to distribute heat properly. This might be caused by a failing pump, blockages in the system, or a failing thermostat. These issues usually worsen over time, so don’t wait until your home feels like an icebox.</p>

                <h2>4. Pilot Light Keeps Going Out</h2>
                <p class="py-1">The pilot light is the small flame that ignites the boiler’s burner. If it keeps going out, it could be due to a faulty thermocouple, a gas supply issue, or an underlying problem with the boiler’s ignition system. This isn’t just inconvenient—it’s potentially dangerous and should be fixed by a qualified engineer immediately.</p>

                <h2>5. Rising Energy Bills</h2>
                <p class="py-1">Boilers that are on the decline often become less efficient, working harder to heat your home and using more fuel in the process. If you’ve noticed a sudden spike in your energy bills without a corresponding change in usage, your boiler might be wasting energy and costing you more than it should.</p>

                <p class="py-1">Keeping an eye out for these signs can save you from unexpected cold snaps and costly emergency repairs. Regular servicing and prompt attention to these warning signals will help ensure your boiler keeps running smoothly for years to come.</p>

                <p class="py-1">Stay warm and cozy, and remember—when in doubt, call a professional. Your boiler (and your peace of mind) will thank you!</p>
                """,
            "author" : "Fred Durst",
            "published_date" : datetime.date(datetime.datetime.now().year, datetime.datetime.now().month, datetime.datetime.now().day),
            "blog_form" : "article-short",
        },
        {
            "title" : "How to prepare your garden for a summer deck installation",
            "slug" : "how-to-prepare-your-garden-for-a-summer-deck-installation",
            "subtitle" : "Thinking of adding a decking area? Getting the groundwork right first is crucial for a long-lasting finish.",
            "abstract" : "Before the timber or composite boards arrive, your garden needs proper preparation. Here is how to clear, level, and treat the ground to avoid future rot.",
            "body_one" : """
                <h2>How to Prepare Your Garden for a Summer Deck Installation</h2>
                <p>Installing a deck in your garden is a fantastic way to enhance outdoor living space, perfect for summer gatherings and relaxation. However, proper preparation is essential to ensure the installation process goes smoothly and your garden remains in great condition. Here’s a step-by-step guide to help you get your garden ready for a summer deck installation.</p>

                <h3>Clear and Measure the Space</h3>
                <p>Start by clearing the designated area of any plants, furniture, or debris that could obstruct the deck installation. Trim back overgrown bushes and remove any garden ornaments or stones. Next, measure the space carefully to confirm the deck dimensions with your contractor, ensuring the design fits comfortably within your garden layout.</p>

                <h3>Assess and Prepare the Ground</h3>
                <p>Check the ground condition where the deck will be placed. If the soil is uneven, consider leveling it to create a stable foundation. Remove any large roots or rocks that might interfere with the deck’s support structures. In some cases, you may need to lay a weed barrier or gravel to improve drainage and prevent future weed growth beneath the deck.</p>

                <h3>Plan for Accessibility and Safety</h3>
                <p>Ensure there is easy access to the site for construction materials and equipment. Clear pathways and make arrangements to protect other parts of your garden from damage during installation. If you have underground utilities or irrigation systems, mark their locations clearly to avoid any accidental disruption.</p>

                <h3>Communicate with Your Installer</h3>
                <p>Discuss your garden’s specifics with your deck installer. Share any concerns about plants you want to preserve or garden features to avoid. Good communication helps tailor the installation process to your garden’s unique needs, resulting in a seamless and efficient project.</p>

                <h3>Final Touches Before Installation</h3>
                <p>Water your garden a day before installation to reduce dust and dirt. Remove pets and children from the area during construction for safety. Having a clean, prepared site will facilitate the work and minimize delays.</p>
                <p>Preparing your garden properly sets the stage for a beautiful and durable deck that will be the centerpiece of your summer outdoor enjoyment.</p>

                <p>If you’re ready to transform your garden with a custom deck, <a href="/contact">contact East Sussex Property Developments</a> for a professional quote tailored to your space and vision. Let the experts help you bring your outdoor dreams to life this summer.</p>
                """,
            "author" : "Fred Durst",
            "published_date" : datetime.date(datetime.datetime.now().year, datetime.datetime.now().month, datetime.datetime.now().day),
            "blog_form" : "article-short",
        },
        {
            "title" : "Should you DIY your kitchen tiling or hire a professional?",
            "slug" : "should-you-diy-your-kitchen-tiling-or-hire-a-professional",
            "subtitle" : "Tiling looks straightforward on video, but a bad layout can ruin the whole room. Weighing the pros and cons.",
            "abstract" : "While painting or basic shelving are great DIY weekend tasks, tiling a kitchen splashback requires precision. We break down when to save cash or call a pro.",
            "body_one" : """
                <h2>Should You DIY Your Kitchen Tiling or Hire a Professional?</h2>
                <p>Tiling your kitchen can dramatically enhance its appearance and functionality. However, when it comes to installing kitchen tiles, many homeowners face the question: should you DIY or hire a professional? Here’s a breakdown of the pros and cons of each approach to help you decide the best option for your kitchen project.</p>

                <h3>DIY Kitchen Tiling: Pros and Cons</h3>
                <p><strong>Pros:</strong></p>
                <ul>
                <li>Cost Savings: Doing it yourself can save on labor costs.</li>
                <li>Personal Satisfaction: Completing the project on your own can be very rewarding.</li>
                <li>Flexible Schedule: You can work on the project at your own pace.</li>
                </ul>

                <p><strong>Cons:</strong></p>
                <ul>
                <li>Skill Required: Tiling requires precision and experience to achieve a professional finish.</li>
                <li>Time-Consuming: Without experience, the job can take much longer than expected.</li>
                <li>Risk of Mistakes: Improper installation can lead to uneven tiles, water damage, or costly repairs.</li>
                </ul>

                <h3>Hiring a Professional: Pros and Cons</h3>
                <p><strong>Pros:</strong></p>
                <ul>
                <li>Expertise and Quality: Professionals bring experience and skill, ensuring a flawless finish.</li>
                <li>Time Efficiency: A professional can complete the job quickly and efficiently.</li>
                <li>Warranty and Peace of Mind: Many professionals offer guarantees on their work, giving you confidence in the durability of your kitchen tiles.</li>
                </ul>

                <p><strong>Cons:</strong></p>
                <ul>
                <li>Higher Initial Cost: Hiring a pro comes with labor fees.</li>
                <li>Scheduling: You’ll need to coordinate with the professional’s availability.</li>
                </ul>

                <h3>What to Consider Before Deciding</h3>
                <ul>
                <li>Your experience level with tiling.</li>
                <li>The complexity and size of the kitchen area.</li>
                <li>Your budget and timeline.</li>
                <li>The value you place on quality and long-term durability.</li>
                </ul>

                <p>For many, hiring a professional is a smart investment that ensures lasting beauty and function in the kitchen. However, if you have the skills, tools, and patience, DIY can be a fulfilling project.</p>

                <p>Ready to get your kitchen tiled with expert precision? Contact <a href="/contact">East Sussex Property Developments</a> for professional tiling services tailored to your style and needs. Let us help you create a kitchen that’s both stunning and durable.</p>
            
            """,
            "author" : "Fred Durst",
            "published_date" : datetime.date(datetime.datetime.now().year, datetime.datetime.now().month, datetime.datetime.now().day),
            "blog_form" : "article-short",
        },
        {
            "title" : "Understanding smart home rewiring for older properties",
            "slug" : "understanding-smart-home-rewiring-for-older-properties",
            "subtitle" : "Upgrading an old house with modern tech? Your current consumer unit and wiring might need an upgrade first.",
            "abstract" : "Bringing smart lighting, smart thermostats, and EV chargers into a periodic home is exciting, but safety comes first. Here is what your electrician will look for.",
            "body_one" : """"
                <h2>Understanding Smart Home Rewiring for Older Properties</h2>
                <p>Older properties often come with outdated electrical systems that may not support the demands of modern smart home technology. Rewiring these homes is essential to safely integrate smart devices and improve overall electrical performance. Here’s what you need to know about smart home rewiring for older properties.</p>

                <h3>Why Rewire an Older Property for Smart Technology?</h3>
                <ul>
                    <li><strong>Safety:</strong> Older wiring may not meet current safety standards, increasing the risk of electrical faults.</li>
                    <li><strong>Capacity:</strong> Modern smart devices require more power and reliable connections, which old wiring might not provide.</li>
                    <li><strong>Compatibility:</strong> Updating wiring ensures seamless integration with smart hubs, lighting, security systems, and more.</li>
                    <li><strong>Future-Proofing:</strong> Rewiring prepares your home for new technologies and energy-efficient solutions.</li>
                </ul>

                <h3>Key Considerations for Rewiring</h3>
                <ul>
                    <li><strong>Assessment:</strong> A professional electrician should inspect your current wiring to identify what needs upgrading.</li>
                    <li><strong>Planning:</strong> Tailored wiring plans ensure smart devices are properly powered and connected throughout the home.</li>
                    <li><strong>Minimizing Disruption:</strong> Skilled electricians work efficiently to limit intrusion and restore your home quickly.</li>
                    <li><strong>Compliance:</strong> All work must meet local electrical codes and regulations for safety and insurance purposes.</li>
                </ul>

                <h3>Benefits of Professional Smart Home Rewiring</h3>
                <ul>
                    <li>Reliable and safe electrical system.</li>
                    <li>Enhanced smart device performance.</li>
                    <li>Increased home value and comfort.</li>
                    <li>Peace of mind knowing the job is done right.</li>
                </ul>

                <p>Thinking about upgrading your older home with smart technology? Contact East Sussex Property Developments for premium electrical services and expert smart home rewiring solutions designed to bring your property into the modern age safely and efficiently.</p>
            """,
            "author" : "Fred Durst",
            "published_date" : datetime.date(datetime.datetime.now().year, datetime.datetime.now().month, datetime.datetime.now().day),
            "blog_form" : "article-short",
        },
        {
            "title" : "How to handle damp and condensation issues before painting",
            "slug" : "how-to-handle-damp-and-condensation-issues-before-painting",
            "subtitle" : "Slapping a fresh coat of paint over a damp patch won't fix it. Learn how to cure the root cause.",
            "abstract" : "Damp walls can cause blistering paint and dangerous mould growth. This guide covers diagnosing penetrative damp versus basic condensation before decorating.",
            "body_one" : "Some text will go here.",
            "author" : "Fred Durst",
            "published_date" : datetime.date(datetime.datetime.now().year, datetime.datetime.now().month, datetime.datetime.now().day),
            "blog_form" : "article-short",
        },

    ]    

    social_data = [
        {
            'title' : 'Facebook',
            'handle' : '@therokgroup',
            'page_uri' : 'https://www.facebook.com/pages/therokgroup/',
            'icon' : '<svg role="img" viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg"><title>Facebook</title><path d="M9.101 23.691v-7.98H6.627v-3.667h2.474v-1.58c0-4.085 1.848-5.978 5.858-5.978.401 0 .955.042 1.468.103a8.68 8.68 0 0 1 1.141.195v3.325a8.623 8.623 0 0 0-.653-.036 26.805 26.805 0 0 0-.733-.009c-.707 0-1.259.096-1.675.309a1.686 1.686 0 0 0-.679.622c-.258.42-.374.995-.374 1.752v1.297h3.919l-.386 2.103-.287 1.564h-3.246v8.245C19.396 23.238 24 18.179 24 12.044c0-6.627-5.373-12-12-12s-12 5.373-12 12c0 5.628 3.874 10.35 9.101 11.647Z"/></svg>'
        },
        {
            'title' : 'X',
            'handle' : '@therokgroup',
            'page_uri' : 'https://www.x.com/therokgroup/',
            'icon' : '<svg role="img" viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg"><title>X</title><path d="M14.234 10.162 22.977 0h-2.072l-7.591 8.824L7.251 0H.258l9.168 13.343L.258 24H2.33l8.016-9.318L16.749 24h6.993zm-2.837 3.299-.929-1.329L3.076 1.56h3.182l5.965 8.532.929 1.329 7.754 11.09h-3.182z"/></svg>'
        },
        {
            'title' : 'TikTok',
            'handle' : '@therokgroup',
            'page_uri' : 'https://www.tiktok.com/therokgroup/',
            'icon' : '<svg role="img" viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg"><title>TikTok</title><path d="M12.525.02c1.31-.02 2.61-.01 3.91-.02.08 1.53.63 3.09 1.75 4.17 1.12 1.11 2.7 1.62 4.24 1.79v4.03c-1.44-.05-2.89-.35-4.2-.97-.57-.26-1.1-.59-1.62-.93-.01 2.92.01 5.84-.02 8.75-.08 1.4-.54 2.79-1.35 3.94-1.31 1.92-3.58 3.17-5.91 3.21-1.43.08-2.86-.31-4.08-1.03-2.02-1.19-3.44-3.37-3.65-5.71-.02-.5-.03-1-.01-1.49.18-1.9 1.12-3.72 2.58-4.96 1.66-1.44 3.98-2.13 6.15-1.72.02 1.48-.04 2.96-.04 4.44-.99-.32-2.15-.23-3.02.37-.63.41-1.11 1.04-1.36 1.75-.21.51-.15 1.07-.14 1.61.24 1.64 1.82 3.02 3.5 2.87 1.12-.01 2.19-.66 2.77-1.61.19-.33.4-.67.41-1.06.1-1.79.06-3.57.07-5.36.01-4.03-.01-8.05.02-12.07z"/></svg>'
        },
         {
            'title' : 'Instagram',
            'handle' : '@therokgroup',
            'page_uri' : 'https://www.instagram.com/users/therokgroup/',
            'icon' : '<svg role="img" viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg"><title>Instagram</title><path d="M7.0301.084c-1.2768.0602-2.1487.264-2.911.5634-.7888.3075-1.4575.72-2.1228 1.3877-.6652.6677-1.075 1.3368-1.3802 2.127-.2954.7638-.4956 1.6365-.552 2.914-.0564 1.2775-.0689 1.6882-.0626 4.947.0062 3.2586.0206 3.6671.0825 4.9473.061 1.2765.264 2.1482.5635 2.9107.308.7889.72 1.4573 1.388 2.1228.6679.6655 1.3365 1.0743 2.1285 1.38.7632.295 1.6361.4961 2.9134.552 1.2773.056 1.6884.069 4.9462.0627 3.2578-.0062 3.668-.0207 4.9478-.0814 1.28-.0607 2.147-.2652 2.9098-.5633.7889-.3086 1.4578-.72 2.1228-1.3881.665-.6682 1.0745-1.3378 1.3795-2.1284.2957-.7632.4966-1.636.552-2.9124.056-1.2809.0692-1.6898.063-4.948-.0063-3.2583-.021-3.6668-.0817-4.9465-.0607-1.2797-.264-2.1487-.5633-2.9117-.3084-.7889-.72-1.4568-1.3876-2.1228C21.2982 1.33 20.628.9208 19.8378.6165 19.074.321 18.2017.1197 16.9244.0645 15.6471.0093 15.236-.005 11.977.0014 8.718.0076 8.31.0215 7.0301.0839m.1402 21.6932c-1.17-.0509-1.8053-.2453-2.2287-.408-.5606-.216-.96-.4771-1.3819-.895-.422-.4178-.6811-.8186-.9-1.378-.1644-.4234-.3624-1.058-.4171-2.228-.0595-1.2645-.072-1.6442-.079-4.848-.007-3.2037.0053-3.583.0607-4.848.05-1.169.2456-1.805.408-2.2282.216-.5613.4762-.96.895-1.3816.4188-.4217.8184-.6814 1.3783-.9003.423-.1651 1.0575-.3614 2.227-.4171 1.2655-.06 1.6447-.072 4.848-.079 3.2033-.007 3.5835.005 4.8495.0608 1.169.0508 1.8053.2445 2.228.408.5608.216.96.4754 1.3816.895.4217.4194.6816.8176.9005 1.3787.1653.4217.3617 1.056.4169 2.2263.0602 1.2655.0739 1.645.0796 4.848.0058 3.203-.0055 3.5834-.061 4.848-.051 1.17-.245 1.8055-.408 2.2294-.216.5604-.4763.96-.8954 1.3814-.419.4215-.8181.6811-1.3783.9-.4224.1649-1.0577.3617-2.2262.4174-1.2656.0595-1.6448.072-4.8493.079-3.2045.007-3.5825-.006-4.848-.0608M16.953 5.5864A1.44 1.44 0 1 0 18.39 4.144a1.44 1.44 0 0 0-1.437 1.4424M5.8385 12.012c.0067 3.4032 2.7706 6.1557 6.173 6.1493 3.4026-.0065 6.157-2.7701 6.1506-6.1733-.0065-3.4032-2.771-6.1565-6.174-6.1498-3.403.0067-6.156 2.771-6.1496 6.1738M8 12.0077a4 4 0 1 1 4.008 3.9921A3.9996 3.9996 0 0 1 8 12.0077"/></svg>'
        },


    ]
    
    list_data = [
        {
             "tag" : "home-hero" ,
             "items": [
                    {
                        'order' : 0,
                        'text' : "Residential Experts",
                        'subtext' : "Turnkey delivery of premium architectural properties, structural extensions, and luxury internal refurbs."
                    },
                    {
                        'order' : 1,
                        'text' : "Commercial Knowhow",
                        'subtext' : "Full-scale structural construction, multi-unit developments, retail storefront rollouts, and office strip-outs."
                    },
                     {
                        'order' : 2,
                        'text' : "Personal Rapport",
                        'subtext' : "Transparent communication, dedicated site supervision, and proactive cost planning right from your initial brief."
                    },

             ]
         
        },
        {
            "tag" : "why-rok" ,
             "items": [
                    {
                        'order' : 0,
                        'text' : "Industry Experience",
                        'subtext' : "With over 20 years industry experience.",
                        'svg' : '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" class="lucide lucide-calendar-icon lucide-calendar"><path d="M8 2v4"/><path d="M16 2v4"/><rect width="18" height="18" x="3" y="4" rx="2"/><path d="M3 10h18"/></svg>'
                    },
                    {
                        'order' : 1,
                        'text' : "Local Knowledge",
                        'subtext' : "Intimate knowledge of our servicable areas.",
                        'svg' : '<svg xmlns="http://www.w3.org/2000/svg"  viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" class="lucide lucide-map-pin-icon lucide-map-pin"><path d="M20 10c0 4.993-5.539 10.193-7.399 11.799a1 1 0 0 1-1.202 0C9.539 20.193 4 14.993 4 10a8 8 0 0 1 16 0"/><circle cx="12" cy="10" r="3"/></svg>'
                    },
                    {
                        'order' : 2,
                        'text' : "Trusted Tradesmen",
                        'subtext' : "Our workforce is vetted to a high standard.",
                        'svg' : '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" class="lucide lucide-shield-icon lucide-shield"><path d="M20 13c0 5-3.5 7.5-7.66 8.95a1 1 0 0 1-.67-.01C7.5 20.5 4 18 4 13V6a1 1 0 0 1 1-1c2 0 4.5-1.2 6.24-2.72a1.17 1.17 0 0 1 1.52 0C14.51 3.81 17 5 19 5a1 1 0 0 1 1 1z"/></svg>'
                    },
                    {
                        'order' : 3,
                        'text' : "No Obligation Site Visits",
                        'subtext' : "We offer free quotes and honest advice, no strings attached.",
                        'svg' : '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" class="lucide lucide-handshake-icon lucide-handshake"><path d="m11 17 2 2a1 1 0 1 0 3-3"/><path d="m14 14 2.5 2.5a1 1 0 1 0 3-3l-3.88-3.88a3 3 0 0 0-4.24 0l-.88.88a1 1 0 1 1-3-3l2.81-2.81a5.79 5.79 0 0 1 7.06-.87l.47.28a2 2 0 0 0 1.42.25L21 4"/><path d="m21 3 1 11h-2"/><path d="M3 3 2 14l6.5 6.5a1 1 0 1 0 3-3"/><path d="M3 4h8"/></svg>'
                    },

             ]
        },
        {
            "tag" : "why-this-matters" ,
             "items": [
                    {
                        'order' : 0,
                        'text' : "Stress Free",
                        'subtext' : "Give yourself one less thing to think about."
                    },
                    {
                        'order' : 1,
                        'text' : "Proven Track Record",
                        'subtext' : "Our projects speak for themselves. We are proud of our work."
                    },
                    {
                        'order' : 2,
                        'text' : "Flexible Schedule",
                        'subtext' : "We can be where you need, when you need us."
                    }

             ]
        },

    ]
    
    policy_data = [
        {
            'title': 'Cookie Policy',
            'nav_title': 'COOKIES',
            'slug' : 'cookies',
            'content' : (
                "Cookie Policy"
                "<p>We use cookies on our website to ensure you get the best experience possible. Cookies are small text files stored on your device that help our website function correctly.</p>"
                "<p>This website exclusively uses functional cookies. These cookies are strictly necessary to provide you with core services and features, such as remembering your preferences, maintaining secure log-in sessions, and ensuring the site loads efficiently. Because these cookies are required for the basic operation of our site, they cannot be disabled.</p>"
                "<p>We do not use any tracking, analytics, targeting, or advertising cookies. Your privacy is fully respected, and no data is shared with third-party tracking services.</p>"
                "<p>By continuing to use our website, you acknowledge and agree to our use of these essential functional cookies. If you have any questions about our cookie usage, please contact our support team.</p>"
            )
        },
        {
            'title': 'Privacy Policy',
            'nav_title': 'PRIVACY',
            'slug' : 'privacy-policy',
            'content' : (
                "<p><strong>Privacy Policy</strong></p>"
                "<p>Your privacy is important to us. This Privacy Policy explains how we collect, use, and protect your personal data when you interact with our website.</p>"
                "<p>Because our website strictly utilizes functional cookies and does not engage in third-party tracking, advertising, or data harvesting, we only collect the minimal personal information necessary to provide our services—such as data you voluntarily provide through contact or login forms.</p>"
                "<p>We take appropriate security measures to prevent unauthorized access, disclosure, or modification of your data. Your information is never sold, rented, or shared with third parties for marketing purposes.</p>"
                "<p>You have the right to access, update, or request the deletion of any personal data we hold about you. If you have any questions regarding your privacy, please feel free to reach out to our team.</p>"
            )
        },
        {
            'title': 'Terms of Service',
            'nav_title': 'TERMS',
            'slug' : 'terms',
            'content' : (
                "<p><strong>Terms of Service</strong></p>"
                "<p>Welcome to our website. By accessing or using our services, you agree to be bound by these Terms of Service and all applicable laws and regulations.</p>"
                "<p>The content, tools, and services provided on this website are for your general information and professional use. Unauthorized use of this website, including attempting to disrupt its security or reverse-engineer its features, is strictly prohibited.</p>"
                "<p>We strive to ensure the website is reliable and accessible, but we provide our services on an 'as-is' and 'as-available' basis without warranties of any kind. We reserve the right to modify or discontinue services at any time without prior notice.</p>"
                "<p>We reserve the right to update these terms periodically. Your continued use of the website following any changes constitutes acceptance of the revised Terms of Service.</p>"
            )
        }
    ]

    review_data = [
        {
            "project_id": 1,
            "rating": 5,
            "text" : "Working with ESPD for our interior remodel has been a pain-free experience from start to finish. Excellent service."
        }
    ]
    
    # 2. Process and insert Services
    print("Populating Categories...")
    for item in cat_data:
        existing_cat = Category.query.filter_by(title=item['title']).first()
        if not existing_cat:
            new_cat = Category(
                title=item['title'],
                description=item['description']
            )
            db.session.add(new_cat)
            db.session.commit()

    print("Populating Services...")
    for item in services_data:
        existing_service = Service.query.filter_by(slug=item["slug"]).first()
        if not existing_service:
            list_title = item['title']+ " Benefits"
            new_list = List(
                tag=list_title
            )
            db.session.add(new_list)
            db.session.flush()
            order = 0
            for benefit in item['benefits_list']:
                list_ben = ListItem(
                    order=order,
                    text=benefit,
                    list_id=new_list.id,
                )
                db.session.add(list_ben)
                order += 1
            db.session.flush()
            new_service = Service(
                title=item["title"],
                trade_title=item['trade_title'],
                slug=item["slug"],
                short_desc=item["short_desc"],
                desc=item["desc"],
                svg=item['svg'],
                benefits_list_id = new_list.id,
                category_id =item['category_id']
            )
            db.session.add(new_service)
            print(f" -> Added Service: {item['title']} [{item['slug']}]")
        else:
            print(f" -> Service already exists: {item['slug']}")


    # 4. Process and insert Locations
    print("Populating Locations...")
    for item in area_data:
        # Check if the location already exists to avoid duplication
        existing_location = Area.query.filter_by(title=item["title"]).first()
        if not existing_location:
            new_location = Area(
                title=item["title"],
                short_desc=item["short_desc"]
            )
            db.session.add(new_location)
            print(f" -> Added Location: {item['title']}")
        else:
            print(f" -> Location already exists: {item['title']}")


    # 2. Populate the sub-locations using Foreign Key lookups
    print("Populating Sub-Locations...")
    for l_item in location_data:
        # Prevent duplicate location entries
        existing_location = Location.query.filter_by(title=l_item["title"]).first()
        
        if not existing_location:
            # Find the parent Area record matching the area_title string
            parent_area = Area.query.filter_by(title=l_item["area_title"]).first()
            
            if parent_area:
                new_location = Location(
                    area_id=parent_area.id, # Map the foreign key dynamically
                    title=l_item["title"],
                    short_description=l_item["short_description"],
                    long_description=l_item["long_description"],
                    slug=l_item['slug']
                )
                db.session.add(new_location)
                print(f" -> Added Location: '{l_item['title']}' under Area: '{l_item['area_title']}'")
            else:
                print(f" !! Warning: Parent Area '{l_item['area_title']}' not found for location '{l_item['title']}'")
        else:
            print(f" -> Location '{l_item['title']}' already exists. Skipping.")



    # 3. Process and insert Projects
    print("Populating Projects...")
    all_services = Service.query.limit(4).all()
    first_location = Location.query.first()
    for item in projects_data:
        existing_project = Project.query.filter_by(slug=item["slug"]).first()
        if not existing_project:
            new_project : Project = Project(
                title=item["title"],
                slug=item["slug"],
                short_desc=item["short_desc"],
                desc=item["desc"],
                featured=item["featured"],
                type = item["type"],
                completed_at = item["completed_at"]
            )
            new_project.services.extend(all_services)
            new_project.location = first_location
            db.session.add(new_project)
            db.session.flush()
            if 'units' in item.keys():
                for unit in item['units']:
                    new_unit : Unit = Unit(
                        title=unit['title'],
                        description=unit['description'],
                        project_id=new_project.id, 
                        slug = unit['slug']

                    )
                    db.session.add(new_unit)
            print(f" -> Added Project: {item['title']} [{item['slug']}]")
        else:
            print(f" -> Project already exists: {item['slug']}")



    print("🌱 Starting article seeding...")
    
    # 2. Use a loop to instantiate your models and track them in a list
    new_articles = []
    for data in article_data:
        # Check if an article with the same slug already exists to prevent crashes
        existing_article = Article.query.filter_by(slug=data['slug']).first()
        
        if not existing_article:
            # The **data syntax unpacks your dictionary straight into the model fields
            article = Article(**data)
            new_articles.append(article)
            print(f"Adding: {data['title']}")
        else:
            print(f"Skipping (Slug already exists): {data['title']}")

    # 3. Add and commit all new records in a single transaction
    if new_articles:
        db.session.add_all(new_articles)
        db.session.commit()
        print(f"🎉 Successfully seeded {len(new_articles)} new articles!")
    else:
        print("Done! No new articles needed to be added.")

    # Final commit to save all locations securely
    db.session.commit()
    print("Location hierarchy successfully seeded!")

    print("Populating Pages and Meta Records...")
    
    # zip() lets us loop through both data arrays side-by-side seamlessly
    for p_info, m_info in zip(page_data, meta_data):
        
        # Prevent duplicates by validating if the page title already exists
        existing_page = Page.query.filter_by(title=p_info["title"]).first()
        
        if not existing_page:
            # 1. Instantiate the Meta record first
            new_meta = Meta(
                title=m_info["title"],
                keywords=m_info["keywords"],
                description=m_info["description"]
            )
            db.session.add(new_meta)
            
            # Flush changes so SQLAlchemy fetches the newly generated meta ID 
            # from the database pool without ending the current transaction block
            db.session.flush()
            
            # 2. Instantiate the Page record and inject the fresh meta ID relationship
            new_page = Page(
                title=p_info["title"],
                subtitle=p_info["subtitle"],
                tag=p_info["tag"],
                meta_id=new_meta.id
            )
            db.session.add(new_page)
            print(f" -> Added Page: '{p_info['title']}' linked to its One-to-One Meta profile.")
        else:
            print(f" -> Page entry '{p_info['title']}' already exists. Skipping.")


    print("Populating socials")
    for data in social_data:
        existing_social = Social.query.filter_by(title=data['title']).first()
        if not existing_social:
            new_social = Social(**data)
            db.session.add(new_social)
            print(f" -> Added Social '{new_social.title}'")


    # 4. Commit changes to the database
    db.session.commit()
    print("Database successfully seeded with unique entries!")

    print("Adding Static List Items.")

    for lst in list_data:
        existing_list = List.query.filter_by(tag=lst['tag']).first()
        if not existing_list:
            new_list = List(tag=lst['tag'])
            db.session.add(new_list)
            db.session.flush()
            for item in lst.get('items', []):
                new_list_item = ListItem(
                    order=item.get('order', 0),
                    text=item.get('text', ''),
                    subtext=item.get('subtext'),
                    list_id=new_list.id,
                    svg=item.get('svg', '')
                )
                db.session.add(new_list_item)
    db.session.commit()

    for policy in policy_data:
        existing_policy =  Policy.query.filter_by(title=policy['title']).first()
        if not existing_policy:
            new_policy = Policy(
                title=policy['title'],
                nav_title=policy['nav_title'],
                content=policy['content'],
                slug=policy['slug']
            )
            db.session.add(new_policy)

    db.session.commit()
        

if __name__ == "__main__":
    app = create_app()

    with app.app_context():
        seed_database()