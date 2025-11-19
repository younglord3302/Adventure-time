const projects = [
  {
    title: "E-Commerce Platform",
    description: "A full-featured e-commerce platform with real-time inventory management, payment processing, and admin dashboard.",
    tech: ["Next.js", "TypeScript", "PostgreSQL", "Stripe"],
    gradient: "from-blue-500 to-cyan-500",
    link: "#",
  },
  {
    title: "Task Management App",
    description: "Collaborative task management application with real-time updates, team workspaces, and advanced filtering.",
    tech: ["React", "Node.js", "MongoDB", "Socket.io"],
    gradient: "from-purple-500 to-pink-500",
    link: "#",
  },
  {
    title: "AI Content Generator",
    description: "AI-powered content generation tool using GPT-4 API for creating blog posts, social media content, and marketing copy.",
    tech: ["Python", "FastAPI", "OpenAI", "React"],
    gradient: "from-green-500 to-emerald-500",
    link: "#",
  },
  {
    title: "Analytics Dashboard",
    description: "Real-time analytics dashboard with data visualization, custom reports, and automated insights for business metrics.",
    tech: ["Vue.js", "D3.js", "Express", "Redis"],
    gradient: "from-orange-500 to-red-500",
    link: "#",
  },
  {
    title: "Social Media Platform",
    description: "Modern social networking platform with posts, stories, messaging, and content recommendation algorithms.",
    tech: ["Next.js", "GraphQL", "PostgreSQL", "AWS"],
    gradient: "from-indigo-500 to-purple-500",
    link: "#",
  },
  {
    title: "DevOps Automation Tool",
    description: "CI/CD pipeline automation tool with deployment management, monitoring, and rollback capabilities.",
    tech: ["Go", "Docker", "Kubernetes", "React"],
    gradient: "from-teal-500 to-blue-500",
    link: "#",
  },
];

export default function Projects() {
  return (
    <section id="projects" className="py-20 bg-gray-900">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="text-center mb-16">
          <h2 className="text-4xl sm:text-5xl font-bold text-white mb-4">
            Featured <span className="bg-gradient-to-r from-blue-400 to-purple-500 bg-clip-text text-transparent">Projects</span>
          </h2>
          <div className="w-24 h-1 bg-gradient-to-r from-blue-400 to-purple-500 mx-auto mb-6"></div>
          <p className="text-gray-400 text-lg max-w-2xl mx-auto">
            A showcase of my recent work and personal projects
          </p>
        </div>

        <div className="grid md:grid-cols-2 lg:grid-cols-3 gap-8">
          {projects.map((project, index) => (
            <div
              key={index}
              className="group bg-gray-950/50 backdrop-blur-sm border border-gray-800 rounded-xl overflow-hidden hover:border-purple-500/50 transition-all duration-300 hover:scale-105"
            >
              <div className={`h-48 bg-gradient-to-br ${project.gradient} relative overflow-hidden`}>
                <div className="absolute inset-0 bg-black/20 group-hover:bg-black/40 transition-all duration-300"></div>
                <div className="absolute inset-0 flex items-center justify-center opacity-0 group-hover:opacity-100 transition-opacity duration-300">
                  <a
                    href={project.link}
                    className="px-6 py-3 bg-white text-gray-900 rounded-full font-semibold hover:bg-gray-100 transition-colors"
                  >
                    View Project
                  </a>
                </div>
              </div>
              
              <div className="p-6">
                <h3 className="text-xl font-bold text-white mb-3 group-hover:text-transparent group-hover:bg-gradient-to-r group-hover:from-blue-400 group-hover:to-purple-500 group-hover:bg-clip-text transition-all">
                  {project.title}
                </h3>
                <p className="text-gray-400 mb-4 leading-relaxed">
                  {project.description}
                </p>
                <div className="flex flex-wrap gap-2">
                  {project.tech.map((tech) => (
                    <span
                      key={tech}
                      className="px-3 py-1 bg-gray-800 text-gray-300 text-sm rounded-full border border-gray-700"
                    >
                      {tech}
                    </span>
                  ))}
                </div>
              </div>
            </div>
          ))}
        </div>

        <div className="text-center mt-12">
          <a
            href="https://github.com"
            target="_blank"
            rel="noopener noreferrer"
            className="inline-flex items-center gap-2 px-8 py-4 bg-gray-800 text-white rounded-full font-semibold hover:bg-gray-700 transition-all duration-300 hover:scale-105"
          >
            View More on GitHub
            <svg className="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M17 8l4 4m0 0l-4 4m4-4H3" />
            </svg>
          </a>
        </div>
      </div>
    </section>
  );
}
