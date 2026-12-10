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
            "title": "Groundwork",
            "trade_title" : "Groundsmen",
            "category_id" : 1,
            "slug": "groundwork",
            "short_desc": "Create a solid foundation for your project with expertly managed groundworks, ensuring long-term stability, reliable drainage, and preparation for every stage of construction.",
            "desc": (
                "Give your development the strongest possible start with professional groundworks designed to support the success of the entire build. "
                "From excavation and site preparation to drainage installation, retaining structures, and reinforced concrete works, every element is carefully planned to create a stable, dependable base. "
                "By establishing the correct levels, controlling water effectively, and preparing the ground for future construction phases, you can move forward with confidence knowing your project is built on secure foundations."
            ),
            "svg" : '<svg fill="currentColor" height="24px" width="24px" version="1.1" id="Icons" xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink"  viewBox="0 0 32 32" xml:space="preserve"><path d="M18,22H6c-2.2,0-4,1.8-4,4s1.8,4,4,4h12c2.2,0,4-1.8,4-4S20.2,22,18,22z M7.9,26.4c0,0.1-0.1,0.2-0.2,0.3 C7.5,26.9,7.3,27,7,27c-0.1,0-0.1,0-0.2,0c-0.1,0-0.1,0-0.2-0.1c-0.1,0-0.1-0.1-0.2-0.1c0,0-0.1-0.1-0.1-0.1 c-0.1-0.1-0.2-0.2-0.2-0.3C6,26.3,6,26.1,6,26c0-0.3,0.1-0.5,0.3-0.7c0,0,0.1-0.1,0.1-0.1c0.1,0,0.1-0.1,0.2-0.1 c0.1,0,0.1,0,0.2-0.1c0.3-0.1,0.7,0,0.9,0.3C7.9,25.5,8,25.7,8,26C8,26.1,8,26.3,7.9,26.4z M12.9,26.4c0,0.1-0.1,0.2-0.2,0.3 c0,0-0.1,0.1-0.2,0.1c0,0-0.1,0.1-0.2,0.1c-0.1,0-0.1,0-0.2,0.1c-0.1,0-0.1,0-0.2,0c-0.3,0-0.5-0.1-0.7-0.3 c-0.1-0.1-0.2-0.2-0.2-0.3c0-0.1-0.1-0.3-0.1-0.4c0-0.3,0.1-0.5,0.3-0.7c0.2-0.2,0.6-0.3,0.9-0.3c0.1,0,0.1,0,0.2,0.1 c0.1,0,0.1,0.1,0.2,0.1c0.1,0,0.1,0.1,0.2,0.1c0,0,0.1,0.1,0.1,0.1c0,0.1,0.1,0.1,0.1,0.2c0,0.1,0,0.1,0.1,0.2c0,0.1,0,0.1,0,0.2 C13,26.1,13,26.3,12.9,26.4z M17.7,26.7c0,0-0.1,0.1-0.2,0.1c0,0-0.1,0.1-0.2,0.1c-0.1,0-0.1,0-0.2,0.1c-0.1,0-0.1,0-0.2,0 c-0.1,0-0.1,0-0.2,0c-0.1,0-0.1,0-0.2-0.1c-0.1,0-0.1-0.1-0.2-0.1c0,0-0.1-0.1-0.1-0.1C16.1,26.5,16,26.3,16,26c0-0.1,0-0.1,0-0.2 c0-0.1,0-0.1,0.1-0.2c0-0.1,0-0.1,0.1-0.2c0-0.1,0.1-0.1,0.1-0.1c0,0,0.1-0.1,0.1-0.1c0.1,0,0.1-0.1,0.2-0.1c0.1,0,0.1,0,0.2-0.1 c0.1,0,0.3,0,0.4,0c0.1,0,0.1,0,0.2,0.1c0.1,0,0.1,0.1,0.2,0.1c0.1,0,0.1,0.1,0.2,0.1c0,0,0.1,0.1,0.1,0.1c0,0.1,0.1,0.1,0.1,0.2 c0,0.1,0,0.1,0.1,0.2c0,0.1,0,0.1,0,0.2C18,26.3,17.9,26.5,17.7,26.7z"/><path d="M30,14c0-0.1,0-0.2-0.1-0.3c0,0,0,0,0,0l-5-11C24.7,2.2,24.4,2,24,2h-3c0,0,0,0,0,0h-4c-0.2,0-0.3,0-0.5,0.1 c0,0-0.1,0-0.1,0.1c0,0,0,0,0,0v0c-0.1,0.1-0.2,0.1-0.2,0.2l-6,8c0,0.1-0.1,0.1-0.1,0.2c0,0,0,0,0,0.1c0,0.1-0.1,0.2-0.1,0.3 c0,0,0,0,0,0v4H8c-2.8,0-5,2.2-5,5c0,0.6,0.4,1,1,1h15c0.6,0,1-0.4,1-1v-4c0-0.1,0-0.2-0.1-0.4c0,0,0-0.1-0.1-0.1 c0-0.1,0-0.1-0.1-0.2l-3.7-4.6L17.8,4h2.6L25,14.1l-2,0.6V14c0-0.6-0.4-1-1-1s-1,0.4-1,1v2c0,0,0,0,0,0.1c0,0.1,0,0.1,0,0.2 c0,0.1,0.1,0.2,0.1,0.3c0,0,0,0.1,0,0.1l1.1,1.7c0.7,1.1,2,1.8,3.3,1.8c1.9,0,3.5-1.3,3.9-3.2l0.5-2.6C30,14.1,30,14.1,30,14 C30,14,30,14,30,14z M12,12h2.5l2.4,3h-0.4c-0.8,0-1.6-0.5-2-1.4c-0.2-0.4-0.5-0.6-0.9-0.6H12V12z M14.8,7.6L14.2,10H13L14.8,7.6z  M22.6,4h0.8l4.3,9.4l-0.7,0.2L22.6,4z"/></svg>',
            "benefits_list": [
                "Build with confidence on a stable and properly prepared foundation.",
                "Reduce the risk of future movement, settlement, and costly structural issues.",
                "Protect your property with effective drainage and water management solutions.",
                "Keep construction running smoothly with accurate site levels and preparation.",
                "Create a durable base for driveways, pathways, slabs, and external works."
            ]
        },
        {
            "title": "Bricklaying",
            "trade_title" : "Bricklayers",
            "category_id" : 2,
            "slug": "bricklaying",
            "short_desc": "Bring your vision to life with precision bricklaying that delivers lasting strength, professional craftsmanship, and an attractive finish that adds value to your property.",
            "desc": (
                "Create durable, visually impressive structures with professional bricklaying tailored to the needs of your project. "
                "Whether you're constructing new walls, extensions, boundary features, or structural masonry elements, high-quality brickwork provides the strength, stability, and appearance your development depends on. "
                "By ensuring accurate alignment, consistent finishes, and robust construction methods, you can achieve a property that not only looks exceptional but also stands the test of time."
            ),
            "svg" : '<svg fill="currentColor" height="24px" width="24px" version="1.1" id="bricklaying-icon" xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink"  viewBox="0 0 32 32" xml:space="preserve"><g><path d="M9,19v-4c0-0.6-0.4-1-1-1H1c-0.6,0-1,0.4-1,1v4c0,0.6,0.4,1,1,1h7C8.6,20,9,19.6,9,19z"/><path d="M31,14h-7c-0.6,0-1,0.4-1,1v4c0,0.6,0.4,1,1,1h7c0.6,0,1-0.4,1-1v-4C32,14.4,31.6,14,31,14z"/><path d="M12,14c-0.6,0-1,0.4-1,1v4c0,0.6,0.4,1,1,1h8c0.6,0,1-0.4,1-1v-4c0-0.6-0.4-1-1-1H12z"/><path d="M6,12h8c0.6,0,1-0.4,1-1V7c0-0.6-0.4-1-1-1H6C5.4,6,5,6.4,5,7v4C5,11.6,5.4,12,6,12z"/><path d="M18,12h8c0.6,0,1-0.4,1-1V7c0-0.6-0.4-1-1-1h-8c-0.6,0-1,0.4-1,1v4C17,11.6,17.4,12,18,12z"/><path d="M14,22H6c-0.6,0-1,0.4-1,1v4c0,0.6,0.4,1,1,1h8c0.6,0,1-0.4,1-1v-4C15,22.4,14.6,22,14,22z"/><path d="M26,22h-8c-0.6,0-1,0.4-1,1v4c0,0.6,0.4,1,1,1h8c0.6,0,1-0.4,1-1v-4C27,22.4,26.6,22,26,22z"/></g></svg>',
            "benefits_list": [
                "Achieve a high-quality finish that enhances the appearance of your property.",
                "Benefit from durable construction designed for long-term performance.",
                "Increase property value with professionally built brickwork features.",
                "Ensure structural integrity through accurate and dependable workmanship.",
                "Create walls, extensions, and external features that complement the overall design."
            ]
        },
        {
            "title": "Carpentry",
            "trade_title" : "Carpenters",
            "category_id" : 2,
            "slug": "carpentry",
            "short_desc": "Transform your property with expert carpentry that combines precision craftsmanship, practical functionality, and high-quality finishes tailored to your space.",
            "desc": (
                "Enhance the comfort, character, and value of your property with professional carpentry solutions designed around your requirements. "
                "From structural timber frameworks and roofing components to bespoke interior features, fitted storage, doors, and finishing joinery, quality carpentry helps bring every element of a project together. "
                "With careful attention to detail, precise workmanship, and durable materials, you can achieve beautifully finished spaces that are both functional and built to last."
            ),
            "svg" : '<svg fill="currentColor" height="24px" width="24px" version="1.1" id="groundworks-icon" xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 32 32" xml:space="preserve"><path d="M31,22.9h-1.9c0.3-2.1,0.3-4.1-0.1-6.1c-0.1-0.3-0.3-0.6-0.6-0.7c-0.3-0.1-0.6-0.1-0.9,0l-0.6,0.4c-0.7-1.9-1.8-3.7-3.2-5.2 c-0.2-0.2-0.5-0.4-0.8-0.3c-0.3,0-0.6,0.2-0.8,0.5l-0.4,0.6c-1.6-1.3-3.4-2.3-5.4-3C16,9,15.7,9.1,15.4,9.3C15.2,9.5,15,9.8,15,10.1 v0.7c-2.1-0.3-4.1-0.3-6.1,0.1c-0.3,0.1-0.6,0.3-0.7,0.6s-0.1,0.6,0,0.9l0.4,0.6c-1.9,0.7-3.7,1.8-5.2,3.2C3.1,16.5,3,16.8,3,17.1 c0,0.3,0.2,0.6,0.5,0.8l0.6,0.4c-1.2,1.4-2,3-2.7,4.7H1c-0.6,0-1,0.4-1,1s0.4,1,1,1h1.2h5.8h16.2h3.8H31c0.6,0,1-0.4,1-1 S31.6,22.9,31,22.9z M19,22.9c0-1.6-1.3-2.9-3-2.9s-3,1.3-3,2.9H7c0.5-4.5,4.4-8.1,9-8.1s8.5,3.5,9,8.1H19z"/></svg>',
            "benefits_list": [
                "Create attractive, functional spaces tailored to your lifestyle and needs.",
                "Add value and character to your property with skilled craftsmanship.",
                "Enjoy durable timber installations designed for long-term performance.",
                "Achieve a seamless finish that complements the overall design of your project.",
                "Benefit from bespoke solutions that maximise space, practicality, and aesthetics."
            ]
        },
        {
            "title": "Roofing",
            "trade_title" : "Roofers",
            "category_id" : 2,
            "slug": "roofing",
            "short_desc": "Protect your property with professional roofing solutions that enhance weather resistance, improve durability, and provide long-term peace of mind.",
            "desc": (
                "Secure your home or development with high-quality roofing designed to withstand the elements while complementing the appearance of your property. "
                "Whether you're installing a new roof, replacing ageing materials, or upgrading roofing components, expert workmanship helps ensure reliable protection and lasting performance. "
                "By investing in a well-constructed roof, you can safeguard your property from weather-related damage, improve energy efficiency, and maintain the value and integrity of your building for years to come."
            ),
            "svg" : '<svg fill="currentColor" height="24px" width="24px" version="1.1" id="groundworks-icon" xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink"  viewBox="0 0 32 32" xml:space="preserve"><g><path d="M29,19h-4.5c-0.3,0-0.5-0.1-0.7-0.3L16,10.5l-7.8,8.2C8,18.9,7.8,19,7.5,19H3c-0.4,0-0.8-0.2-0.9-0.6 C1.9,18,2,17.6,2.3,17.3l13-14c0.4-0.4,1.1-0.4,1.5,0l13,14c0.3,0.3,0.3,0.7,0.2,1.1C29.8,18.8,29.4,19,29,19z"/></g><path d="M24.5,21c-0.8,0-1.6-0.3-2.2-0.9L16,13.4l-6.3,6.7C9.1,20.7,8.3,21,7.5,21H6v7c0,0.6,0.4,1,1,1h18c0.6,0,1-0.4,1-1v-7H24.5z"/></svg>',
            "benefits_list": [
                "Protect your property from rain, wind, and other harsh weather conditions.",
                "Reduce the risk of costly water ingress and structural damage.",
                "Improve the long-term value and appearance of your property.",
                "Benefit from durable roofing systems designed for lasting performance.",
                "Enhance energy efficiency and comfort throughout the building."
            ]
        },
        {
            "title": "Partitioning",
            "trade_title" : "Partitioniers",
            "category_id" : 2,
            "slug": "partitioning",
             "short_desc": "Maximise the functionality of your property by creating flexible, well-organised spaces that support changing needs without the cost of major structural alterations.",
            "desc": (
                "Transform open areas into practical, efficient environments with professional partitioning solutions designed around the way you use your space. "
                "Whether you're creating additional rooms, improving privacy, defining work areas, or optimising the layout of a commercial or residential property, expertly installed partitions provide a fast and effective solution. "
                "By making better use of available space, you can improve comfort, organisation, and functionality while maintaining a clean, professional finish that complements the overall design of the property."
            ),
            "svg" : '<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="lucide lucide-brick-wall-icon lucide-brick-wall"><rect width="18" height="18" x="3" y="3" rx="2"/><path d="M12 9v6"/><path d="M16 15v6"/><path d="M16 3v6"/><path d="M3 15h18"/><path d="M3 9h18"/><path d="M8 15v6"/><path d="M8 3v6"/></svg>',
            "benefits_list": [
                "Create additional rooms or zones without major structural work.",
                "Improve privacy and separation within homes, offices, or commercial spaces.",
                "Make better use of available floor space and building layouts.",
                "Adapt spaces more easily to changing requirements and future needs.",
                "Achieve a clean, professional finish that enhances the overall environment."
            ]
        },
        {
            "title": "Plastering",
            "trade_title" : "Plasterers",
            "category_id" : 2,
            "slug": "plastering",
            "short_desc": "Achieve smooth, flawless walls and ceilings that create the perfect foundation for decorating, improving both the appearance and value of your property.",
            "desc": (
                "Transform interior spaces with professional plastering that delivers clean, durable surfaces ready for painting, wallpapering, or finishing treatments. "
                "Whether you're renovating existing rooms, repairing damaged surfaces, or completing a new build, high-quality plastering helps create a polished and professional appearance throughout the property. "
                "By ensuring smooth, even finishes and long-lasting durability, you can enhance the overall look, feel, and quality of your living or working environment while preparing it for years of use."
            ),
            "svg" : '<svg fill="currentColor" height="24px" width="24px" version="1.1" id="groundworks-icon" xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink"  viewBox="0 0 32 32" xml:space="preserve"><path d="M28.4,3.6c-0.7-0.7-1.6-0.9-2.5-0.8h0l-14,2.7C10.6,5.8,9.6,6.7,9.2,8c-0.4,1.2-0.1,2.5,0.8,3.4l4.6,4.6l-0.9,0.9l-0.8-0.8 c-0.4-0.4-1-0.4-1.4-0.1l-7.6,6.4c-0.9,0.7-1.4,1.8-1.4,2.9c0,1.1,0.4,2.2,1.2,3c0.8,0.8,1.8,1.2,2.9,1.2c0.1,0,0.1,0,0.2,0 c1.1,0,2.2-0.6,2.9-1.4l6.4-7.6c0.3-0.4,0.3-1-0.1-1.4l-0.8-0.8l0.9-0.9l4.6,4.6c0.7,0.7,1.5,1,2.4,1c0.3,0,0.7-0.1,1-0.2 c1.2-0.4,2.2-1.4,2.4-2.7l2.7-14C29.3,5.2,29,4.3,28.4,3.6z"/></svg>',
            "benefits_list": [
                "Create perfectly smooth surfaces ready for decoration and finishing.",
                "Improve the appearance and overall quality of interior spaces.",
                "Repair damaged or uneven walls and ceilings for a refreshed look.",
                "Increase the value and appeal of your property with professional finishes.",
                "Enjoy durable surfaces designed to withstand everyday wear and tear."
            ]
        },
        {
            "title": "Electrical Work",
            "trade_title" : "Electricians",
            "category_id" : 1,
            "slug": "electrical-work",
            "short_desc": "Power your property with safe, reliable electrical installations that enhance convenience, improve functionality, and support modern living and working environments.",
            "desc": (
                "Create a property that is fully equipped for the demands of everyday life with professional electrical installations designed around your needs. "
                "From integrated wiring and consumer units to plug sockets, lighting systems, switches, and specialist electrical fittings, quality electrical work ensures every space is safe, efficient, and practical to use. "
                "By investing in expertly installed electrical systems, you can improve comfort, support future technologies, and enjoy dependable performance throughout your home or commercial property for years to come."
            ),
            "svg" : '<svg fill="currentColor" height="24px" width="24px" version="1.1" id="groundworks-icon" xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink"  viewBox="0 0 32 32" xml:space="preserve"> <path d="M29.7,17.3l-13-14c-0.4-0.4-1.1-0.4-1.5,0l-13,14C2,17.6,1.9,18,2.1,18.4C2.2,18.8,2.6,19,3,19h3v9c0,0.6,0.4,1,1,1h7 c0.6,0,1-0.4,1-1s-0.4-1-1-1H8v-8.2c0.1,0,0.2-0.1,0.2-0.2l7.8-8.2l7.8,8.2c0.1,0.1,0.1,0.1,0.2,0.2V27h-5c-1.1,0-2-0.9-2-2 c0,0,0-0.1,0-0.1c1.7-0.4,3-2,3-3.9v-3c0-0.6-0.4-1-1-1v-2c0-0.6-0.4-1-1-1s-1,0.4-1,1v2h-2v-2c0-0.6-0.4-1-1-1s-1,0.4-1,1v2	c-0.6,0-1,0.4-1,1v3c0,1.9,1.3,3.4,3,3.9c0,0,0,0.1,0,0.1c0,2.2,1.8,4,4,4h6c0.6,0,1-0.4,1-1v-9h3c0.4,0,0.8-0.2,0.9-0.6 C30.1,18,30,17.6,29.7,17.3z"/></svg>',
            "benefits_list": [
                "Enjoy safe and reliable electrical systems throughout your property.",
                "Enhance convenience with well-planned power, lighting, and socket locations.",
                "Improve the functionality of living and working spaces.",
                "Support modern appliances, technologies, and future electrical requirements.",
                "Increase property value with professionally installed electrical infrastructure."
            ]
        },
        {
            "title": "Plumbing",
            "trade_title" : "Plumbers",
            "category_id" : 1,
            "slug": "plumbing",
             "short_desc": "Equip your property with dependable plumbing systems that provide efficient water distribution, reliable drainage, and everyday comfort throughout your home or commercial space.",
            "desc": (
                "Ensure your property functions smoothly with professional plumbing installations designed to support modern living and working environments. "
                "From water supply pipework and drainage systems to kitchens, bathrooms, sanitaryware, and utility connections, quality plumbing creates the infrastructure that keeps a building operating efficiently. "
                "By investing in expertly installed plumbing systems, you can improve comfort, reduce the risk of future issues, and enjoy reliable access to clean water and effective waste management for years to come."
            ),
            "svg" : '<svg fill="currentColor" width="24px" height="24px" version="1.1" id="groundworks-icon" xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 32 32" xml:space="preserve"><g id="SVGRepo_bgCarrier" stroke-width="0"></g><g id="SVGRepo_tracerCarrier" stroke-linecap="round" stroke-linejoin="round"></g><g id="SVGRepo_iconCarrier"><!-- Uploaded to: SVG Repo, www.svgrepo.com, Generator: SVG Repo Mixer Tools --> <g> <path d="M18.8,25c-0.5,0.5-0.8,1.2-0.8,2v2c0,0.6,0.4,1,1,1h10c0.6,0,1-0.4,1-1v-2c0-0.8-0.3-1.5-0.8-2H18.8z"></path> <path d="M13.2,7C13.7,6.5,14,5.8,14,5V3c0-0.6-0.4-1-1-1H3C2.4,2,2,2.4,2,3v2c0,0.8,0.3,1.5,0.8,2H13.2z"></path> <path d="M18.7,20h1.1c0.1,0,0.2,0.1,0.2,0.2V23h8v-4c0-3.9-3.1-7-7-7h-2.3c-0.3-0.6-1-1-1.7-1h-2c-0.7,0-1.4,0.4-1.7,1h-1.1 c-0.1,0-0.2-0.1-0.2-0.2V9H4v4c0,3.9,3.1,7,7,7h2.3c0.3,0.6,1,1,1.7,1h2C17.7,21,18.4,20.6,18.7,20z"></path> </g> </g></svg>',
            "benefits_list": [
                "Enjoy reliable access to clean water throughout your property.",
                "Improve the functionality and comfort of kitchens, bathrooms, and utility spaces.",
                "Reduce the risk of leaks, blockages, and costly water-related damage.",
                "Benefit from efficient drainage and waste management systems.",
                "Increase the value and long-term performance of your property with professional plumbing installations."
            ]
        },
                
        
        {
            "title": "Glazing",
            "trade_title" : "Glazers",
            "category_id" : 2,
            "slug": "glazing",
            "short_desc": "Enhance your property with high-quality glazing and window installations that improve natural light, energy efficiency, security, and overall comfort.",
            "desc": (
                "Transform the appearance and performance of your property with professionally installed windows and glazing solutions. "
                "Whether you're upgrading existing units or fitting windows as part of a new build, quality glazing helps create brighter, more comfortable living and working spaces while improving the building's thermal performance. "
                "By investing in modern window installations, you can reduce heat loss, enhance security, minimise external noise, and add lasting value to your property through improved aesthetics and functionality."
            ),
            "svg" : '<svg fill="currentColor" height="24px" width="24px" version="1.1" id="groundworks-icon" xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink"  viewBox="0 0 32 32" xml:space="preserve"><g><path d="M17,15h13V3c0-0.6-0.4-1-1-1H17V15z M25.7,5.3c0.4,0.4,0.4,1,0,1.4l-5,5C20.5,11.9,20.3,12,20,12s-0.5-0.1-0.7-0.3 c-0.4-0.4-0.4-1,0-1.4l5-5C24.7,4.9,25.3,4.9,25.7,5.3z M19.3,6.3l1-1c0.4-0.4,1-0.4,1.4,0s0.4,1,0,1.4l-1,1C20.5,7.9,20.3,8,20,8 s-0.5-0.1-0.7-0.3C18.9,7.3,18.9,6.7,19.3,6.3z"/><path d="M15,15V2H3C2.4,2,2,2.4,2,3v12H15z M4.3,6.3l1-1c0.4-0.4,1-0.4,1.4,0s0.4,1,0,1.4l-1,1C5.5,7.9,5.3,8,5,8S4.5,7.9,4.3,7.7 C3.9,7.3,3.9,6.7,4.3,6.3z M4.3,10.3l5-5c0.4-0.4,1-0.4,1.4,0s0.4,1,0,1.4l-5,5C5.5,11.9,5.3,12,5,12s-0.5-0.1-0.7-0.3 C3.9,11.3,3.9,10.7,4.3,10.3z"/><path d="M15,17H2v12c0,0.6,0.4,1,1,1h12V17z M4.3,20.3l1-1c0.4-0.4,1-0.4,1.4,0s0.4,1,0,1.4l-1,1C5.5,21.9,5.3,22,5,22 s-0.5-0.1-0.7-0.3C3.9,21.3,3.9,20.7,4.3,20.3z M5.7,25.7C5.5,25.9,5.3,26,5,26s-0.5-0.1-0.7-0.3c-0.4-0.4-0.4-1,0-1.4l5-5 c0.4-0.4,1-0.4,1.4,0s0.4,1,0,1.4L5.7,25.7z"/><path d="M17,17v13h12c0.6,0,1-0.4,1-1V17H17z M19.3,20.3l1-1c0.4-0.4,1-0.4,1.4,0s0.4,1,0,1.4l-1,1C20.5,21.9,20.3,22,20,22 s-0.5-0.1-0.7-0.3C18.9,21.3,18.9,20.7,19.3,20.3z M25.7,20.7l-5,5C20.5,25.9,20.3,26,20,26s-0.5-0.1-0.7-0.3c-0.4-0.4-0.4-1,0-1.4 l5-5c0.4-0.4,1-0.4,1.4,0S26.1,20.3,25.7,20.7z"/></g></svg>',
            "benefits_list": [
                "Increase natural light to create brighter and more inviting spaces.",
                "Improve energy efficiency and reduce heat loss throughout the property.",
                "Enhance security with modern, professionally installed window systems.",
                "Reduce external noise for a quieter and more comfortable environment.",
                "Boost the appearance and value of your property with attractive glazing solutions."
            ]
        },
        {
            "title": "Floor Tiling",
            "trade_title" : "Floor Tilers",
            "category_id" : 3,
            "slug": "floor-tiling",
            "short_desc": "Enhance your property with professionally installed floor tiling that combines durability, practicality, and timeless style for busy residential and commercial spaces.",
            "desc": (
                "Create attractive, hard-wearing floors that are built to withstand everyday use while complementing the design of your property. "
                "Whether you're renovating a kitchen, bathroom, hallway, living area, or commercial space, quality floor tiling provides a durable and low-maintenance surface that performs for years to come. "
                "By choosing expertly laid floor tiles, you can achieve a flawless finish that improves the appearance of your interior, simplifies cleaning and maintenance, and adds lasting value to your property."
            ),
            "svg" : '<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="lucide lucide-inspection-panel-icon lucide-inspection-panel"><rect width="18" height="18" x="3" y="3" rx="2"/></svg>',
            "benefits_list": [
                "Achieve a stylish, professional finish that enhances the overall appearance of your space.",
                "Benefit from durable flooring designed to withstand heavy daily use.",
                "Enjoy low-maintenance surfaces that are easy to clean and care for.",
                "Improve the value and appeal of your property with high-quality tiled flooring.",
                "Choose from a wide range of finishes to match your design preferences and interior style."
            ]
        },
        {
            "title": "Wall Tiling",
            "trade_title" : "Wall tilers",
            "category_id" : 3,
            "slug": "wall-tiling",
            "short_desc": "Elevate the appearance and practicality of your interiors with expertly installed wall tiling that delivers lasting durability, easy maintenance, and a premium finish.",
            "desc": (
                "Enhance kitchens, bathrooms, utility rooms, and commercial spaces with professional wall tiling designed to combine style with everyday practicality. "
                "Whether you're creating a contemporary feature wall, protecting surfaces in high-moisture areas, or completing a full renovation, quality wall tiling provides an attractive and durable solution. "
                "By choosing expertly fitted tiles, you can achieve a flawless finish that is easy to maintain, resistant to daily wear, and capable of enhancing both the appearance and value of your property for years to come."
            ),
            "svg" : '<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="lucide lucide-inspection-panel-icon lucide-inspection-panel"><rect width="18" height="18" x="3" y="3" rx="2"/></svg>',
            "benefits_list": [
                "Create elegant, professional-looking interiors with a high-quality finish.",
                "Protect walls from moisture, stains, and everyday wear and tear.",
                "Enjoy low-maintenance surfaces that are simple to clean and maintain.",
                "Enhance the value and visual appeal of your property.",
                "Choose from a wide range of styles, colours, and finishes to suit your design goals."
            ]
        },
        {
            "title": "Painting",
            "trade_title" : "Painters",
            "category_id" : 3,
            "slug": "painting",
             "short_desc": "Refresh and personalise your property with professional painting services that enhance appearance, protect surfaces, and create spaces you'll enjoy for years to come.",
            "desc": (
                "Transform the look and feel of your property with high-quality painting that brings colour, character, and a flawless finish to every room. "
                "Whether you're updating a single space, renovating an entire property, or completing a new build, professional painting helps create clean, attractive environments that reflect your style and vision. "
                "By investing in expertly applied finishes, you can improve the overall appearance of your property, protect surfaces from everyday wear, and increase both the comfort and value of your home or commercial space."
            ),
            "svg" : '<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="lucide lucide-paint-bucket-icon lucide-paint-bucket"><path d="M11 7 6 2"/><path d="M18.992 12H2.041"/><path d="M21.145 18.38A3.34 3.34 0 0 1 20 16.5a3.3 3.3 0 0 1-1.145 1.88c-.575.46-.855 1.02-.855 1.595A2 2 0 0 0 20 22a2 2 0 0 0 2-2.025c0-.58-.285-1.13-.855-1.595"/><path d="m8.5 4.5 2.148-2.148a1.205 1.205 0 0 1 1.704 0l7.296 7.296a1.205 1.205 0 0 1 0 1.704l-7.592 7.592a3.615 3.615 0 0 1-5.112 0l-3.888-3.888a3.615 3.615 0 0 1 0-5.112L5.67 7.33"/></svg>',
            "benefits_list": [
                "Create bright, attractive spaces that reflect your personal style or brand.",
                "Enhance the appearance and perceived value of your property.",
                "Protect walls, ceilings, and woodwork from everyday wear and tear.",
                "Refresh tired or outdated interiors and exteriors with a modern finish.",
                "Enjoy a professional, long-lasting result that elevates the overall quality of your space."
            ]
        },
        {
            "title": "Decorating",
            "trade_title" : "Decorators",
            "category_id" : 3,
            "slug": "decorating",
            "short_desc": "Bring personality, style, and sophistication to your property with professional decorating that transforms ordinary spaces into environments you'll be proud to showcase.",
            "desc": (
                "Create interiors that reflect your vision with expert decorating designed to enhance both the appearance and atmosphere of your property. "
                "Whether you're refreshing a single room, renovating an entire home, or completing a commercial project, professional decorating helps bring together colours, finishes, textures, and design elements to achieve a cohesive and polished result. "
                "By investing in high-quality decorating, you can create spaces that feel welcoming, stylish, and uniquely tailored to your preferences while increasing the overall appeal and value of your property."
            ),
            "svg" : '<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="lucide lucide-paint-bucket-icon lucide-paint-bucket"><path d="M11 7 6 2"/><path d="M18.992 12H2.041"/><path d="M21.145 18.38A3.34 3.34 0 0 1 20 16.5a3.3 3.3 0 0 1-1.145 1.88c-.575.46-.855 1.02-.855 1.595A2 2 0 0 0 20 22a2 2 0 0 0 2-2.025c0-.58-.285-1.13-.855-1.595"/><path d="m8.5 4.5 2.148-2.148a1.205 1.205 0 0 1 1.704 0l7.296 7.296a1.205 1.205 0 0 1 0 1.704l-7.592 7.592a3.615 3.615 0 0 1-5.112 0l-3.888-3.888a3.615 3.615 0 0 1 0-5.112L5.67 7.33"/></svg>',
            "benefits_list": [
                "Create beautiful, personalised spaces that reflect your style and taste.",
                "Enhance the atmosphere and character of your home or commercial property.",
                "Achieve a polished, professionally finished appearance throughout your interiors.",
                "Increase the visual appeal and overall value of your property.",
                "Transform outdated spaces into modern, welcoming environments."
            ]
        },
        {
            "title": "Site Clearance",
            "trade_title" : "Clearers",
            "category_id" : 1,
            "slug": "site-clearance",
            "short_desc": "Prepare your site for a successful build with professional site clearance that creates a safe, organised, and construction-ready environment from day one.",
            "desc": (
                "Start your project on the right footing with comprehensive site clearance designed to remove obstacles and prepare land for development. "
                "Whether you're clearing vegetation, removing debris, dismantling unwanted structures, or preparing previously used land for construction, professional site clearance helps create a clean, safe, and accessible workspace. "
                "By ensuring the site is properly prepared before construction begins, you can improve efficiency, reduce delays, and provide the ideal conditions for a smooth and successful building project."
            ),
            "svg" : '<svg fill="currentColor" height="24px" width="24px" version="1.1" id="groundworks-icon" xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink"  viewBox="0 0 32 32" xml:space="preserve"><path d="M31,25h-0.6l-7.7-8.7c-0.3-0.3-0.7-0.4-1.1-0.3C21.3,16.2,21,16.6,21,17h-2.2l-1.5-7.5c0-0.2-0.1-0.3-0.1-0.5H19 c0.6,0,1-0.4,1-1s-0.4-1-1-1h-4.7H12h-1c-1.7,0-3,1.3-3,3v3H4v-2c0-0.6-0.4-1-1-1s-1,0.4-1,1v2.2c-1.2,0.4-2,1.5-2,2.8v4 c0,0.5,0.1,1,0.3,1.4C0.1,21.9,0,22.4,0,23c0,2.2,1.8,4,4,4s4-1.8,4-4h4c0,2.2,1.8,4,4,4s4-1.8,4-4c0-1-0.4-2-1.1-2.7 c0-0.1,0.1-0.2,0.1-0.3v-1h2v3.6c0,1.2,0.5,2.3,1.3,3.1c0.8,0.8,1.9,1.3,3.1,1.3H30c0,0,0,0,0,0c0,0,0,0,0,0h1c0.6,0,1-0.4,1-1 S31.6,25,31,25z M14.3,9c0.5,0,0.9,0.4,1,0.9l1.3,6.4L13,14.7V9H14.3z M11,9v4.8l-1-0.4V10C10,9.4,10.4,9,11,9z M4,25 c-1.1,0-2-0.9-2-2s0.9-2,2-2s2,0.9,2,2S5.1,25,4,25z M16,25c-1.1,0-2-0.9-2-2s0.9-2,2-2s2,0.9,2,2S17.1,25,16,25z"/></svg>',
            "benefits_list": [
                "Create a clean and construction-ready site from the outset of your project.",
                "Improve safety by removing hazards, waste, and unwanted obstructions.",
                "Reduce the risk of delays caused by poor site preparation.",
                "Enable easier access for construction teams, equipment, and materials.",
                "Establish the ideal foundation for efficient and successful project delivery."
            ]
        },
      
    ]

    projects_data = [
        {
            "title": "Seaford Extension",
            "slug": "collingwood-bachelor",
            "short_desc": "Full-scale interior and exterior renovation of a block of residential flats, transforming dilapidated units into modern, compliant, and highly rentable living spaces.",
            "desc": (
                "This extensive project involved the complete strip-out and modernization of a multi-unit residential building, requiring seamless coordination across all major trades. "
                "The structural phase began with precision bricklaying to repair external masonry and alter internal layouts for a more open, efficient floor plan. "
                
            ),
            "featured": True,
            "type": "Commerical",
            "completed_at" : datetime.date(year=2026, month=2, day=19),
        },
        {
            "title": "Langley Play House",
            "slug": "langley-play-house",
            "short_desc": "Custom design and construction of a charming multi-story children's playhouse, featuring quality timber craftsmanship and a safe, imaginative outdoor play space.",
            "desc": (
                "This project involved the design and installation of a bespoke children's playhouse, created to provide a fun, safe, and imaginative space for outdoor play. "
                "The build focused on quality timber construction, with careful attention to sturdy framing, weatherproofing, and child-friendly detailing throughout. "
                "The finished playhouse was installed and finished on-site, blending naturally into the surrounding garden setting."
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
            "title": "East Sussex Property Developments | Property Development Services",
            "description": "East Sussex Property Developments delivers professional, fully certified construction, electrical, plumbing, and decorating services across East Sussex.",
            "keywords": "ESPD, construction services, property developers, home renovators, certified electricians, professional plumbing, contracting, East Sussex decorators"
        },
        {
            "title": "Our Projects | Property Developments across the South East",
            "description": "Explore our recent trade projects, including historic barn restorations, high-end commercial nightclub builds in Eastbourne, and multi-unit flat renovations.",
            "keywords": "construction portfolio, building case studies, nightclub fit-out Eastbourne, barn restoration, structural brickwork examples, ESPD projects"
        },
        {
            "title": "Our Services | Foundational, Structural & Decorative Services",
            "description": "From structural brickwork and flawless plastering to fully certified electrical rewires and comprehensive plumbing, discover our range of premium trade services.",
            "keywords": "accredited electrical engineering, boiler installation, home extensions, plastering rendering, interior decorating, commercial plumbing services"
        },
        {
            "title": "Contact Us | Request a Free Consultation",
            "description": "Get in touch with our team today for a comprehensive consultation on your upcoming residential or commercial build across London, Kent, Sussex, and Surrey.",
            "keywords": "contact ESPD, hire builders London, emergency plumbing Sussex, commercial trade quote, request electrical inspection, construction consultation"
        },
        {
            "title": "Areas We Serve | Eastbourne, Hastings, Bexhill, Brighton",
            "description": "Looking for reliable tradesmen in Eastbourne and the surrounding areas? East Sussex Property Developments provides expert services to your doorstep.",
            "keywords": "East Sussex Property Developers, Property Developers East Sussex, Building Services East Susex, Tradesmen in East Sussex, Builders in Eastbourne, Builders in Bexhill "
        },
        {
            "title": "Our Blog | Stay up to date with our latest thoughts.",
            "description": "Get expert home maintenance advice, seasonal property tips, and trade insights from the pros at East Sussex Property Developments. Learn how to care for your plumbing, electrics, heating, and garden with our practical guides.",
            "keywords": "East Sussex Property Developments blog, building tips, trade insights Eastbourne, DIY property advice, Construction Guides, electrical safety tips, Renovation advice, seasonal garden maintenance, local building advice, East Sussex Builders News"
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
                "Proudly delivering professional trade services to homes and businesses across East Sussex."
            )
        },
         {
            "title" : "Our Blog",
            "tag": "Blog",

            "subtitle" : (
                "We have a lot to say over here ar East Sussex Property Developments. Check for regular updates."
            )
        },
    ]
    
    article_data = [
        {
            "title" : "From Blueprint to Move-In Day: The Full Range of Trade Services Under One Roof",
            "slug" : "from-blueprint-to-move-in-day-the-full-range-of-trade-services-under-one-roof",
            "subtitle" : "Bringing bricklaying, electrical, plumbing, carpentry, roofing, and decorating services together to create a more coordinated and efficient building experience from start to finish.",
            "abstract" : "Every successful building project relies on multiple skilled trades working in harmony. Each stage plays an essential role in the finished result.",
            "body_one" : f"""
                <p class="py-1">
                    A successful building project takes more than a good plan. It depends on skilled trades working together, in the right order, with clear communication from the first foundations to the final finishing touches. When one provider coordinates the work, the whole process can feel more straightforward.
                </p>

                <h2>One Team for Every Stage</h2>

                <p class="py-1">
                    A single provider can bring together the trades needed to take a project from a set of plans to a finished space:
                </p>

                <ul>
                    <li><span>Bricklaying</span> creates the structure, walls, and key architectural features.</li>
                    <li><span>Electrical work</span> installs wiring, lighting, sockets, and other essential systems.</li>
                    <li><span>Plumbing</span> provides water supply, drainage, and the fittings that make kitchens and bathrooms functional.</li>
                    <li><span>Carpentry</span> covers structural timber, doors, frames, storage solutions, and detailed joinery.</li>
                    <li><span>Roofing</span> protects the building from the elements and helps make it weatherproof.</li>
                    <li><span>Painting and decorating</span> add the final colours, finishes, and details that make a space feel complete.</li>
                </ul>

                <p class="py-1">
                    Each trade has its own expertise, but the work is closely connected. Electrical and plumbing routes may need to be planned before walls are closed. Carpentry must align with the wider layout, while roofing and bricklaying need to work together to protect the structure. Finishing work comes last, once the underlying work is ready.
                </p>

                <h2>Why Coordination Matters</h2>

                <p class="py-1">
                With multiple trades involved, timing and communication are essential. If one task runs late or project requirements change, the next stage may need to adjust as well. A provider coordinating the trades can help keep everyone informed, schedule work efficiently, and resolve issues before they affect the wider project.
                </p>

                <p class="py-1">
                Having one main point of contact can also make it easier to discuss schedules, priorities, and progress. Rather than relaying updates between separate contractors, clients can work with a coordinated service provider that understands how all stages of the project fit together.
                </p>

                <h2>A Smoother Path to Move-In Day</h2>

                <p class="py-1">
                Bringing bricklaying, electrical work, plumbing, carpentry, roofing, painting, and decorating under one roof can reduce the effort involved in managing a project. It supports a more joined-up approach, from the initial plans and structural work through to the finishing details.
                </p>

                <p class="py-1">
                The result is a clearer process, better coordination between trades, and a project that is easier to manage. When the people building, fitting, and finishing a space are working towards the same plan, moving from blueprint to move-in day can feel much more seamless.
                </p>

                <h2>Your Complete Building Partner</h2>

                <p class="py-1">
                Whether you are planning a new build, renovation, extension, or property improvement project, <span>East Sussex Property Developments</span> provides bricklaying, electrical work, plumbing, carpentry, roofing, painting, and decorating services in one place. By bringing every stage of the project together under a single trusted team, we help deliver a smoother, more coordinated experience from the first plans through to the final finishing touches. Contact <span>East Sussex Property Developments</span> to discuss your project and discover how our complete range of trade services can help bring your vision to life.
                </p>        
              """,
            "author" : "Fred Durst",
            "published_date" : datetime.date(datetime.datetime.now().year, datetime.datetime.now().month, datetime.datetime.now().day),
            "blog_form" : "article-short",

            
        },
        {
            "title" : "Five Signs You Need a Professional Electrician (And Why You Shouldn’t DIY It)",
            "slug" : "five-signs-you-need-a-professional-electrician-and-why-you-shouldnt-diy-it",
            "subtitle" : "Five common electrical warning signs that could indicate a serious fault and why calling a qualified electrician is often the safest and most effective solution.",
            "abstract" : "Electrical issues can develop gradually, making them easy to overlook until they become a safety risk. Frequent circuit breaker trips, warm outlets, flickering lights, burning smells, and outdated electrical fittings can all point to underlying problems that require professional attention.",
            "body_one" : """
                <h1>5 Signs You Need a Professional Electrician (And Why You Shouldn’t DIY It)</h1>

                <p>
                Electrical problems aren’t always obvious, but ignoring warning signs can put your property and the people in it at risk. If you notice any of the following issues, it is important to arrange an inspection with a qualified electrician rather than attempting a repair yourself.
                </p>

                <h2>1. Breakers Trip Repeatedly</h2>

                <p>
                A circuit breaker may occasionally trip as part of its job to protect your electrical system. However, if it trips frequently, there may be an overloaded circuit, a faulty appliance, or another underlying problem that requires professional diagnosis. Continuously resetting a breaker without identifying the cause can allow a potentially serious issue to persist.
                </p>

                <h2>2. Outlets or Switches Feel Warm</h2>

                <p>
                Warm outlets and switches, along with discoloration, buzzing noises, or sparking, can indicate an electrical fault. Stop using the affected outlet or switch and arrange an electrician’s inspection as soon as possible. If you notice smoke or flames, leave the area immediately and contact emergency services.
                </p>

                <h2>3. Lights Flicker or Dim Unexpectedly</h2>

                <p>
                A single flickering bulb may simply need replacing. However, if multiple lights flicker or dim, particularly when appliances are switched on, it could suggest a problem with the wiring or electrical circuits. A qualified electrician can safely investigate and identify the cause.
                </p>

                <h2>4. You Notice Burning Smells or Unusual Buzzing</h2>

                <p>
                A persistent burning smell, crackling sound, or unusual buzzing near an outlet, switch, or consumer unit should never be ignored. If it is safe to do so, stop using the affected area and contact a professional electrician promptly. If smoke or fire is present, evacuate the property and contact emergency services immediately.
                </p>

                <h2>5. You Rely on Extension Cords or Outdated Fittings</h2>

                <p>
                Frequent dependence on extension leads, loose outlets, or ageing electrical fittings may indicate that your property’s electrical system no longer meets your needs. An electrician can assess the installation and recommend suitable upgrades to improve both safety and convenience.
                </p>

                <h2>Why Not Handle Electrical Work Yourself?</h2>

                <p>
                Electrical work can expose you to electric shock, burns, fire hazards, and serious injury. Incorrect repairs may also damage wiring, appliances, or the building itself. In many cases, electrical work must comply with relevant regulations and should be carried out by a suitably qualified professional.
                </p>

                <p>
                What appears to be a simple fault can often be a symptom of a larger issue hidden behind walls, ceilings, or electrical fixtures. Without the proper training, tools, and testing equipment, it can be difficult to identify the root cause safely and accurately.
                </p>

                <p>
                A professional electrician has the expertise to diagnose faults, complete appropriate repairs, and verify that the completed work is safe. If something seems wrong with your electrical system, avoid touching exposed wiring or attempting a DIY fix, and arrange a professional inspection instead.
                </p>

                <h2>Need a Trusted Electrical Service?</h2>

                <p>
                Whether you're experiencing recurring electrical faults, planning a property renovation, upgrading outdated wiring, or simply want peace of mind that your installation is safe, <span>East Sussex Property Developments</span> can help. As part of our complete property improvement and building service, we provide professional electrical work alongside bricklaying, plumbing, carpentry, roofing, painting, and decorating. Contact <span>East Sussex Property Developments</span> today to discuss your project and discover how our fully coordinated range of trade services can support your property from start to finish.
                </p>
            """,
            "author" : "Fred Durst",
            "published_date" : datetime.date(datetime.datetime.now().year, datetime.datetime.now().month, datetime.datetime.now().day),
            "blog_form" : "article-short",
        },
        {
            "title" : "The Roof Over Your Head: What Every Property Owner Should Know About Roofing Maintenance",
            "slug" : "the-roof-over-your-head-what-every-property-owner-should-know-about-roofing-maintenance",
            "subtitle" : "Practical roofing maintenance tips for property owners, including common warning signs, inspection routines, and when to call a professional roofer.",
            "abstract" : "Your roof is one of the most important parts of your property, protecting it from the weather throughout the year. Regular maintenance can help identify small issues before they develop into leaks, structural damage, or costly repairs. This article outlines the most common roofing problems to watch for, including damaged tiles, leaks, blocked gutters, and signs of moisture in the attic.",
            "body_one" : """
                <h1></h1>
                <p>
                Your roof protects your property from rain, wind, sun, and changing temperatures. Regular roof maintenance can help identify small issues before they develop into leaks or costly repairs. Knowing what to look for, and when to contact a professional roofer, can help you care for your roof with confidence.
                </p>
                <h2>Common Roofing Problems to Watch For</h2>
                <p>
                Roofing materials naturally wear over time, and severe weather can accelerate deterioration. Keep an eye out for the following warning signs:
                </p>
                <ul>
                    <li><span>Missing, cracked, or curling shingles or tiles</span>, which can leave the roof more vulnerable to water penetration.</li>
                    <li><span>Leaks or water stains</span> on ceilings, walls, or within the loft or attic space.</li>
                    <li><span>Damaged flashing</span> around chimneys, vents, skylights, and roof edges.</li>
                    <li><span>Blocked or overflowing gutters</span>, which can prevent rainwater from draining correctly.</li>
                    <li><span>Loose or damaged roof components</span> following strong winds, heavy rain, or falling branches.</li>
                    <li><span>Dampness, mould, or daylight visible in the attic</span>, which may indicate a roofing or ventilation issue.</li>
                </ul>
                <p>
                Some warning signs can be spotted from the ground, while others may only become apparent during a professional inspection. For example, a ceiling stain may appear some distance away from the point where water actually entered the roof.
                </p>
                <h2>How Often Should You Maintain Your Roof?</h2>
                <p>
                A simple maintenance routine can help identify potential issues before they become more serious:
                </p>
                <ul>
                    <li><span>Twice a year:</span> Carry out a visual inspection during spring and autumn, looking for obvious signs of damage from ground level and ensuring gutters and downpipes remain clear.</li>
                    <li><span>After severe weather:</span> Check for visible damage following storms, strong winds, or hail. Avoid climbing onto the roof yourself.</li>
                    <li><span>As part of regular property maintenance:</span> Inspect the attic or loft for signs of moisture, unusual odours, or daylight showing through the roof structure.</li>
                    <li><span>Periodically:</span> Consult a roofing professional about how often your roof should receive a more detailed inspection. The ideal schedule will depend on the age, materials, condition, and exposure of the roof.</li>
                </ul>
                <p>
                Routine checks are valuable, but they should not replace a professional assessment, particularly if the roof is older or has previously undergone repairs.
                </p>
                <h2>When Should You Call a Roofing Professional?</h2>
                <p>
                Contact a roofer if you notice leaks, missing or damaged roofing materials, loose flashing, sagging areas, or persistent moisture within the attic. Professional advice is also recommended following significant storm damage or whenever you are uncertain about the condition of the roof.
                </p>
                <p>
                Avoid climbing onto a roof to inspect or repair it yourself. Roof surfaces can be slippery, steep, and potentially unstable, creating a serious risk of falls and injury. A qualified roofing professional has the experience, safety equipment, and expertise needed to assess the roof safely and recommend appropriate repairs.
                </p>
                <h2>Make Roof Care Part of Property Maintenance</h2>

                <p>
                Regular roof inspections and timely repairs can help protect your property and reduce the likelihood of a minor issue developing into a larger and more expensive problem. Taking a proactive approach to maintenance can help extend the lifespan of your roof and safeguard the structure beneath it.
                </p>

                <p>
                If you spot signs of damage, have concerns about the condition of your roof, or simply want peace of mind, arranging a professional assessment can provide clear guidance on any work that may be required.
                </p>

                <h2>Need Professional Roofing Services?</h2>

                <p>
                Whether you require a roof inspection, repairs following storm damage, routine maintenance, or support as part of a wider property improvement project, <span>East Sussex Property Developments</span> can help. Our experienced team provides roofing services alongside bricklaying, electrical work, plumbing, carpentry, painting, and decorating, giving you access to a complete range of property services under one roof. Contact <span>East Sussex Property Developments</span> today to discuss your requirements and discover how our coordinated approach can help protect and improve your property.
                </p>
                """,
            "author" : "Fred Durst",
            "published_date" : datetime.date(datetime.datetime.now().year, datetime.datetime.now().month, datetime.datetime.now().day),
            "blog_form" : "article-short",
        }

    ]    

    social_data = [
        {
            'title' : 'Facebook',
            'handle' : '@eastsussexpropertydevelopments',
            'page_uri' : 'https://www.facebook.com/pages/eastsussexpropertydevelopments/',
            'icon' : '<svg role="img" viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg"><title>Facebook</title><path d="M9.101 23.691v-7.98H6.627v-3.667h2.474v-1.58c0-4.085 1.848-5.978 5.858-5.978.401 0 .955.042 1.468.103a8.68 8.68 0 0 1 1.141.195v3.325a8.623 8.623 0 0 0-.653-.036 26.805 26.805 0 0 0-.733-.009c-.707 0-1.259.096-1.675.309a1.686 1.686 0 0 0-.679.622c-.258.42-.374.995-.374 1.752v1.297h3.919l-.386 2.103-.287 1.564h-3.246v8.245C19.396 23.238 24 18.179 24 12.044c0-6.627-5.373-12-12-12s-12 5.373-12 12c0 5.628 3.874 10.35 9.101 11.647Z"/></svg>'
        },
        {
            'title' : 'X',
            'handle' : '@eastsussexpropertydevelopments',
            'page_uri' : 'https://www.x.com/eastsussexpropertydevelopments/',
            'icon' : '<svg role="img" viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg"><title>X</title><path d="M14.234 10.162 22.977 0h-2.072l-7.591 8.824L7.251 0H.258l9.168 13.343L.258 24H2.33l8.016-9.318L16.749 24h6.993zm-2.837 3.299-.929-1.329L3.076 1.56h3.182l5.965 8.532.929 1.329 7.754 11.09h-3.182z"/></svg>'
        },
        {
            'title' : 'TikTok',
            'handle' : '@eastsussexpropertydevelopments',
            'page_uri' : 'https://www.tiktok.com/eastsussexpropertydevelopments/',
            'icon' : '<svg role="img" viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg"><title>TikTok</title><path d="M12.525.02c1.31-.02 2.61-.01 3.91-.02.08 1.53.63 3.09 1.75 4.17 1.12 1.11 2.7 1.62 4.24 1.79v4.03c-1.44-.05-2.89-.35-4.2-.97-.57-.26-1.1-.59-1.62-.93-.01 2.92.01 5.84-.02 8.75-.08 1.4-.54 2.79-1.35 3.94-1.31 1.92-3.58 3.17-5.91 3.21-1.43.08-2.86-.31-4.08-1.03-2.02-1.19-3.44-3.37-3.65-5.71-.02-.5-.03-1-.01-1.49.18-1.9 1.12-3.72 2.58-4.96 1.66-1.44 3.98-2.13 6.15-1.72.02 1.48-.04 2.96-.04 4.44-.99-.32-2.15-.23-3.02.37-.63.41-1.11 1.04-1.36 1.75-.21.51-.15 1.07-.14 1.61.24 1.64 1.82 3.02 3.5 2.87 1.12-.01 2.19-.66 2.77-1.61.19-.33.4-.67.41-1.06.1-1.79.06-3.57.07-5.36.01-4.03-.01-8.05.02-12.07z"/></svg>'
        },
         {
            'title' : 'Instagram',
            'handle' : '@eastsussexpropertydevelopments',
            'page_uri' : 'https://www.instagram.com/users/eastsussexpropertydevelopments/',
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
            "tag" : "why-espd" ,
             "items": [
                    {
                        'order' : 0,
                        'text' : "Industry Experience",
                        'subtext' : "Couldn't ask for a better package deal.",
                        'svg' : '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" class="lucide lucide-calendar-icon lucide-calendar"><path d="M8 2v4"/><path d="M16 2v4"/><rect width="18" height="18" x="3" y="4" rx="2"/><path d="M3 10h18"/></svg>'
                    },
                    {
                        'order' : 1,
                        'text' : "Local Knowledge",
                        'subtext' : "The least stressful project I have ever taken on.",
                        'svg' : '<svg xmlns="http://www.w3.org/2000/svg"  viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" class="lucide lucide-map-pin-icon lucide-map-pin"><path d="M20 10c0 4.993-5.539 10.193-7.399 11.799a1 1 0 0 1-1.202 0C9.539 20.193 4 14.993 4 10a8 8 0 0 1 16 0"/><circle cx="12" cy="10" r="3"/></svg>'
                    },
                    {
                        'order' : 2,
                        'text' : "Trusted Tradesmen",
                        'subtext' : "A big thank you to East Sussex Property Developments.",
                        'svg' : '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" class="lucide lucide-shield-icon lucide-shield"><path d="M20 13c0 5-3.5 7.5-7.66 8.95a1 1 0 0 1-.67-.01C7.5 20.5 4 18 4 13V6a1 1 0 0 1 1-1c2 0 4.5-1.2 6.24-2.72a1.17 1.17 0 0 1 1.52 0C14.51 3.81 17 5 19 5a1 1 0 0 1 1 1z"/></svg>'
                    },
                    {
                        'order' : 3,
                        'text' : "No Obligation Site Visits",
                        'subtext' : "This renovation has exceeded all expectations.",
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