// src/features/studentFeature/Component/Footer.jsx
import React from "react";
import Logo from "../../../assets/img.png"; // logo local

export default function Footer() {
    return (
        <footer className="bg-gray-900 text-white pt-10 pb-6">
            <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
                <div className="grid grid-cols-1 md:grid-cols-3 gap-8 mb-8">
                    {/* Logo + description */}
                    <div>
                        <img className="h-10 mb-4" src={Logo} alt="Logo" />
                        <p className="text-gray-400">
                            Celebration is your go-to platform for managing events, resources, and more.
                        </p>
                    </div>

                    {/* Quick Links */}
                    <div>
                        <h3 className="text-white font-semibold mb-4">Quick Links</h3>
                        <ul className="space-y-2">
                            {["Features", "Solutions", "Pricing", "Resources"].map((item) => (
                                <li key={item}>
                                    <a
                                        href="#"
                                        className="text-gray-400 hover:text-blue-500 transition-colors"
                                    >
                                        {item}
                                    </a>
                                </li>
                            ))}
                        </ul>
                    </div>

                    {/* Newsletter */}
                    <div>
                        <h3 className="text-white font-semibold mb-4">Subscribe</h3>
                        <p className="text-gray-400 mb-4">Get the latest updates and offers.</p>
                        <form className="flex flex-col sm:flex-row gap-2">
                            <input
                                type="email"
                                placeholder="Your email"
                                className="w-full px-4 py-2 rounded-md border border-gray-700 bg-gray-800 text-white placeholder-gray-400 focus:outline-none focus:ring-2 focus:ring-blue-500"
                            />
                            <button
                                type="submit"
                                className="px-4 py-2 bg-blue-600 hover:bg-blue-700 rounded-md font-semibold transition-colors"
                            >
                                Subscribe
                            </button>
                        </form>
                    </div>
                </div>

                {/* Bottom bar */}
                <div className="border-t border-gray-700 pt-6 flex flex-col md:flex-row justify-between items-center text-gray-400 text-sm">
                    <p>© 2025 Celebration. All rights reserved.</p>
                    <div className="flex space-x-4 mt-4 md:mt-0">
                        {["Terms", "Privacy", "Contact"].map((item) => (
                            <a
                                key={item}
                                href="#"
                                className="hover:text-white transition-colors"
                            >
                                {item}
                            </a>
                        ))}
                    </div>
                </div>
            </div>
        </footer>
    );
}
