{% extends "partials/layout.html.tpl" %}
{% block title %} - Experience{% endblock %}
{% block content %}
    {% set experience = [
        {
            "title": "Partner",
            "company": "Frontdoor",
            "location": "Porto, Portugal",
            "start": "Oct 2023",
            "end": "Present",
            "description": [
                "As a partner at Frontdoor I'm responsible for the development of Omni, a web-based ERP that aims to change what businesses expect from their core operating systems.",
                "I'm directly involved in replacing the outdated practices of traditional ERPs with a user-friendly platform, making life easier for everyone from the back office to the front line."
            ],
            "bullets": [
                "Development of the Omni ERP platform",
                "Tech roadmap definition",
                "Coding of core parts of the technology",
                "Definition and implementation of the infrastructure as code"
            ],
            "technologies": "Python, JavaScript, Colony Framework, Docker, Terraform, Nomad"
        },
        {
            "title": "Partner & Advisor",
            "company": "Hive Solutions",
            "location": "Porto, Portugal",
            "start": "Oct 2008",
            "end": "Present",
            "description": [
                "As a co-founder and original CEO of this tech boutique, I was responsible for assembling the original team and planning the initial projects.",
                "Responsible for the development of the Colony plugin framework (OSGI equivalent), Appier web framework and Netius network library.",
                "Worked with companies like IBM, Microsoft, and Under Armour"
            ],
            "bullets": [
                "Responsible for global company strategy",
                "Marketing and sales iteration and execution",
                "Tech roadmap definition",
                "Planning and development of core technology for company support",
                "Hands-on coding across multiple projects"
            ],
            "technologies": "Python, C#, JavaScript, TypeScript, Node.js, Appier Framework, React.js, React Native, Django, Flask, MySQL, PostgreSQL"
        },
        {
            "title": "Senior Engineering Manager",
            "company": "Kraken",
            "location": "San Francisco, United States (Remote)",
            "start": "Jan 2024",
            "end": "Nov 2026",
            "description": [
                "As a Senior Engineering Manager at Kraken I was responsible for the management of a 30+ member team that delivered the technology behind client onboarding and KYC (Know Your Customer).",
                "I was directly responsible for the definition and execution of the Onboarding and KYC tech roadmap, in close articulation with the Product, Compliance and Design teams.",
                "As part of my responsibilities I drove the reduction of friction across the client onboarding funnel, while keeping it aligned with the heterogeneous compliance frameworks that rule the financial and crypto systems around the globe."
            ],
            "bullets": [
                "Responsible for the Onboarding and KYC engineering domain",
                "Definition of the domain tech strategy",
                "Tech roadmap creation and execution",
                "Reduction of friction across the client onboarding funnel",
                "Alignment of onboarding with heterogeneous global compliance frameworks",
                "Team growth plan definition and implementation",
                "Coding of core parts of the technology",
                "Active member in the code review process"
            ],
            "technologies": "Rust, TypeScript, React.js, React Native, MySQL"
        },
        {
            "title": "Principal Engineer",
            "company": "Amplemarket",
            "location": "San Francisco, United States (Remote)",
            "start": "Mar 2023",
            "end": "Jan 2024",
            "description": [
                "As the only Principal Engineer in the company I was responsible for technology experimentation, coordination and execution of new Engineering initiatives.",
                "I was directly accountable for the coaching of senior members working together with them to ensure their success and their team's success.",
                "As a member of Engineering Leadership team I participated in the definition of the company's Engineering vision and strategy."
            ],
            "bullets": [
                "Member of Engineering Leadership team",
                "Operational management of one of the Engineering teams",
                "Definition of Engineering strategy",
                "Technology experimentation and execution",
                "Management of customer's tech relationships",
                "Coding of core parts of the technology"
            ],
            "technologies": "Ruby, Typescript, PostgreSQL, Redis, Elasticsearch, Docker, GCP"
        },
        {
            "title": "Chief Technology Officer (CTO)",
            "company": "PlatformE",
            "location": "Porto, Portugal",
            "start": "Mar 2019",
            "end": "Jan 2023",
            "description": [
                "As the CTO of PlatformE I was responsible for the management of a 30+ member team that delivered the technology that powered PlatformE's vision.",
                "I was directly responsible in the planning and coordination of the: Software Development, Quality Assurance, DevOps and UI/UX Design teams at PlatformE.",
                "As part of my responsibilities as CTO, I managed Platforme's tech representation with clients such as Adidas, Dior, Hermès, GUCCI, and FENDI."
            ],
            "bullets": [
                "Responsible for tech representation at exec committee",
                "Definition of tech strategy",
                "Tech roadmap creation and execution",
                "Team growth plan definition and implementation",
                "Creation of legacy tech maintenance plan",
                "Coding of core parts of the technology",
                "Active member in the code review process",
                "Design of stream-based event-driven architecture"
            ],
            "technologies": "Python, Rust, TypeScript, JavaScript, Node.js, Deno, Appier Framework, Vue.js, React.js, React Native, Three.js, Apache Kafka"
        },
        {
            "title": "VP of Engineering",
            "company": "PlatformE",
            "location": "Porto, Portugal",
            "start": "Mar 2017",
            "end": "Feb 2019",
            "description": [
                "Leading the Engineering team through a period of growth at PlatformE I was responsible for the planning and management of the team through the restructuring and re-alignment process.",
                "I was directly responsible for growing the team from a small structure of fewer than 5 members to a medium-sized structure of almost 20 members.",
                "Helped migrate codebase from a legacy monolith into a flexible microservices-supported tech platform."
            ],
            "bullets": [
                "Development and implementation of the first-ever year-long tech roadmap at PlatformE",
                "Creation of pivoting plan towards microservices strategy",
                "Experimentation with real-time 3D engines - Unreal Engine, Eevee (Blender), Three.js",
                "Implementation of aggressive HR growth plan (100% YoY)",
                "Code reviewing with meticulous quality standards",
                "Development the initial Vue.js apps and component (design system) framework"
            ],
            "technologies": "Python, Rust, Kotlin, Swift, Objective-C, Appier Framework, Vue.js, Unreal Engine, Three.js"
        },
        {
            "title": "Head of Engineering",
            "company": "PlatformE",
            "location": "Porto, Portugal",
            "start": "Jan 2015",
            "end": "Feb 2017",
            "description": [
                "As one of the co-founders and the initial tech member of the company, I was responsible for the creation and growth of the original tech team.",
                "During this time I was directly involved in the creation of the original codebase that went up to be the foundation of PlatformE's platform for MTO."
            ],
            "bullets": [
                "Responsible for the initial tech stack definition",
                "Definition and implementation of CI/CD pipelines",
                "Planning and execution of recruitment plan",
                "Development of initial software solution",
                "Implementation of the core engine of composition in C and C++"
            ],
            "technologies": "Python, JavaScript, C, C++, Appier Framework, React.js, MySQL, PostgreSQL"
        },
        {
            "title": "Partner & Advisor",
            "company": "Oiôba",
            "location": "Porto, Portugal",
            "start": "Feb 2015",
            "end": "Sep 2023",
            "description": [
                "Joined the company during the growth stage and implemented an online strategy from both a strategic and technical.",
                "Developed marketing and commercial skills critical for the success of this retail venture.",
                "Helped grow the business 10x using e-commerce as the main revenue stream, migrating away from a legacy Facebook-driven approach."
            ],
            "bullets": [
                "Responsible for e-commerce strategy",
                "Execution of the technical roadmap",
                "Fast track iteration of product according to market needs"
            ],
            "technologies": "Python, JavaScript, TypeScript, Appier Framework, React Native, React.js"
        },
        {
            "title": "Co-Founder & Advisor",
            "company": "Cobeacon",
            "location": "Porto, Portugal",
            "start": "Jun 2017",
            "end": "Oct 2018",
            "description": [
                "Helped in the initial bootstrap of a startup company dedicated to the optimization of logistics and last-mile operations.",
                "As someone that joined the company early on, I participated in the development of the initial working version of the product which included:"
            ],
            "bullets": [
                "Definition of the tech stack",
                "Creation of product roadmap",
                "Planning and execution of CI/CD pipeline",
                "Deployment and management of the initial tech infrastructure using AWS"
            ],
            "technologies": "Kotlin, Python, Android SDK, Appier Framework, MongoDB"
        },
        {
            "title": "Software Developer",
            "company": "The Hive Project",
            "location": "Porto, Portugal",
            "start": "Jun 2008",
            "end": "Sep 2008",
            "description": [
                "Developed and lead the foundation of a small startup targeting the SME enterprise software market.",
                "Responsible for the management and maintenance of several open-source projects used in the creation of SME software. Guided a small team of engineers during the growth stage of a startup, working in engineering, business development, and management roles."
            ],
            "bullets": [],
            "technologies": "Java, Python"
        },
        {
            "title": "Software Development Engineer",
            "company": "Microsoft",
            "location": "Copenhagen, Denmark",
            "start": "Mar 2007",
            "end": "May 2008",
            "description": [
                "Worked on the development of a product configuration solution for the Microsoft Dynamics AX ERP system.",
                "Developed a compiler for a declarative programming language used for product configuration restrictions definition.",
                "Worked together with partners like BMW to provide a market-ready solution."
            ],
            "bullets": [],
            "technologies": "X++, C++, C#, Microsoft SQL Server"
        }
    ] %}
    {{ menu("experience") }}
    <section class="header">
        <h1>Experience</h1>
        <p class="condensed">
            Close to two decades of building software and the teams behind it,
            from a compiler at Microsoft to engineering organisations of more than thirty people.<br/>
            The same story, ready to print, lives in the <a class="simple" href="https://{{ resume }}" target="_blank" rel="noopener">résumé</a>.
        </p>
    </section>
    <section class="links experience">
        <dl>
            {% for role in experience %}
                {% set since = role.start.split(" ")|last %}
                {% set until = "Now" if role.end == "Present" else role.end.split(" ")|last %}
                <dt>{{ since }}{% if until != since %} - {{ until }}{% endif %}</dt>
                <dd>
                    <details>
                        <summary>
                            <span class="role">{{ role.title }}, {{ role.company }}</span>
                            <span class="weak">{{ role.start }} - {{ role.end }}</span>
                        </summary>
                        <div class="details">
                            <span class="weak">{{ role.location }}</span>
                            {% for line in role.description %}
                                <p>{{ line }}</p>
                            {% endfor %}
                            {% if role.bullets %}
                                <ul>
                                    {% for bullet in role.bullets %}
                                        <li>{{ bullet }}</li>
                                    {% endfor %}
                                </ul>
                            {% endif %}
                            {% if role.technologies %}
                                <span class="weak">{{ role.technologies }}</span>
                            {% endif %}
                        </div>
                    </details>
                </dd>
            {% endfor %}
        </dl>
    </section>
{% endblock %}
