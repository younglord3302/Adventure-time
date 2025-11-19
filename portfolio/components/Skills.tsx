"use client";

import { useState } from "react";

const skillCategories = {
  Frontend: [
    { name: "React", level: 95 },
    { name: "Next.js", level: 90 },
    { name: "TypeScript", level: 88 },
    { name: "Tailwind CSS", level: 92 },
    { name: "Vue.js", level: 80 },
  ],
  Backend: [
    { name: "Node.js", level: 90 },
    { name: "Python", level: 85 },
    { name: "PostgreSQL", level: 82 },
    { name: "MongoDB", level: 88 },
    { name: "GraphQL", level: 80 },
  ],
  DevOps: [
    { name: "Docker", level: 85 },
    { name: "AWS", level: 80 },
    { name: "CI/CD", level: 82 },
    { name: "Kubernetes", level: 75 },
    { name: "Git", level: 95 },
  ],
  Tools: [
    { name: "VS Code", level: 95 },
    { name: "Figma", level: 78 },
    { name: "Postman", level: 90 },
    { name: "Jest", level: 85 },
    { name: "Webpack", level: 80 },
  ],
};

export default function Skills() {
  const [activeCategory, setActiveCategory] = useState<keyof typeof skillCategories>("Frontend");

  return (
    <section id="skills" className="py-20 bg-gray-950">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="text-center mb-16">
          <h2 className="text-4xl sm:text-5xl font-bold text-white mb-4">
            My <span className="bg-gradient-to-r from-blue-400 to-purple-500 bg-clip-text text-transparent">Skills</span>
          </h2>
          <div className="w-24 h-1 bg-gradient-to-r from-blue-400 to-purple-500 mx-auto mb-6"></div>
          <p className="text-gray-400 text-lg max-w-2xl mx-auto">
            A comprehensive toolkit of technologies I use to bring ideas to life
          </p>
        </div>

        <div className="flex flex-wrap justify-center gap-4 mb-12">
          {Object.keys(skillCategories).map((category) => (
            <button
              key={category}
              onClick={() => setActiveCategory(category as keyof typeof skillCategories)}
              className={`px-6 py-3 rounded-full font-semibold transition-all duration-300 ${
                activeCategory === category
                  ? "bg-gradient-to-r from-blue-500 to-purple-600 text-white shadow-lg shadow-purple-500/50"
                  : "bg-gray-800 text-gray-400 hover:bg-gray-700 hover:text-white"
              }`}
            >
              {category}
            </button>
          ))}
        </div>

        <div className="grid md:grid-cols-2 gap-8 max-w-4xl mx-auto">
          {skillCategories[activeCategory].map((skill, index) => (
            <div
              key={skill.name}
              className="bg-gray-900/50 backdrop-blur-sm border border-gray-800 rounded-xl p-6 hover:border-purple-500/50 transition-all duration-300"
              style={{ animationDelay: `${index * 100}ms` }}
            >
              <div className="flex justify-between items-center mb-3">
                <h3 className="text-white font-semibold text-lg">{skill.name}</h3>
                <span className="text-blue-400 font-bold">{skill.level}%</span>
              </div>
              <div className="w-full bg-gray-800 rounded-full h-3 overflow-hidden">
                <div
                  className="h-full bg-gradient-to-r from-blue-500 to-purple-600 rounded-full transition-all duration-1000 ease-out"
                  style={{ width: `${skill.level}%` }}
                ></div>
              </div>
            </div>
          ))}
        </div>

        <div className="mt-16 grid grid-cols-2 md:grid-cols-4 gap-8 max-w-4xl mx-auto">
          {["JavaScript", "Python", "Docker", "AWS", "React", "Node.js", "PostgreSQL", "Git"].map((tech) => (
            <div
              key={tech}
              className="bg-gray-900/30 backdrop-blur-sm border border-gray-800 rounded-lg p-4 text-center hover:border-blue-500/50 hover:scale-105 transition-all duration-300"
            >
              <p className="text-gray-300 font-medium">{tech}</p>
            </div>
          ))}
        </div>
      </div>
    </section>
  );
}
