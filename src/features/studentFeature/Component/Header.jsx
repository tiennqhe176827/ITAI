// src/features/studentFeature/Component/Header.jsx
import React, { useState } from "react";
import Logo from "../../../assets/img.png"; // logo local

export default function Header() {
    const [menuOpen, setMenuOpen] = useState(false);

    return (
        <header className="pb-6 bg-white lg:pb-0 shadow-md">
            <div className="px-4 mx-auto max-w-7xl sm:px-6 lg:px-8">
                {/* Navbar */}
                <nav className="flex items-center justify-between h-16 lg:h-20">
                    {/* Logo */}
                    <div className="flex-shrink-0">
                        <a href="#" className="flex">
                            <img className="w-auto h-8 lg:h-10" src={Logo} alt="Logo" />
                        </a>
                    </div>

                    {/* Mobile menu button */}
                    <button
                        type="button"
                        className="inline-flex p-2 text-black transition-all duration-200 rounded-md lg:hidden focus:bg-gray-100 hover:bg-gray-100"
                        onClick={() => setMenuOpen(!menuOpen)}
                    >
                        {/* Hamburger */}
                        <svg
                            className={`${menuOpen ? "hidden" : "block"} w-6 h-6`}
                            xmlns="http://www.w3.org/2000/svg"
                            fill="none"
                            viewBox="0 0 24 24"
                            stroke="currentColor"
                        >
                            <path
                                strokeLinecap="round"
                                strokeLinejoin="round"
                                strokeWidth={2}
                                d="M4 8h16M4 16h16"
                            />
                        </svg>

                        {/* X icon */}
                        <svg
                            className={`${menuOpen ? "block" : "hidden"} w-6 h-6`}
                            xmlns="http://www.w3.org/2000/svg"
                            fill="none"
                            viewBox="0 0 24 24"
                            stroke="currentColor"
                        >
                            <path
                                strokeLinecap="round"
                                strokeLinejoin="round"
                                strokeWidth={2}
                                d="M6 18L18 6M6 6l12 12"
                            />
                        </svg>
                    </button>

                    {/* Desktop menu */}
                    <div className="hidden lg:flex lg:items-center lg:ml-auto lg:space-x-10">
                        {["Features", "Solutions", "Resources", "Pricing"].map((item) => (
                            <a
                                key={item}
                                href="#"
                                className="text-base font-medium text-black transition-all duration-200 hover:text-blue-600 focus:text-blue-600"
                            >
                                {item}
                            </a>
                        ))}
                    </div>

                    {/* Desktop button */}
                    <a
                        href="#"
                        className="hidden lg:inline-flex items-center justify-center px-4 py-3 ml-10 text-base font-semibold text-white transition-all duration-200 bg-blue-600 border border-transparent rounded-md hover:bg-blue-700 focus:bg-blue-700"
                    >
                        Get started now
                    </a>
                </nav>

                {/* Mobile menu */}
                {menuOpen && (
                    <nav className="pt-4 pb-6 bg-white border border-gray-200 rounded-md shadow-md lg:hidden">
                        <div className="flow-root">
                            <div className="flex flex-col px-6 -my-2 space-y-1">
                                {["Features", "Solutions", "Resources", "Pricing"].map((item) => (
                                    <a
                                        key={item}
                                        href="#"
                                        className="inline-flex py-2 text-base font-medium text-black transition-all duration-200 hover:text-blue-600 focus:text-blue-600"
                                    >
                                        {item}
                                    </a>
                                ))}
                            </div>
                        </div>

                        <div className="px-6 mt-6">
                            <a
                                href="#"
                                className="inline-flex justify-center px-4 py-3 text-base font-semibold text-white transition-all duration-200 bg-blue-600 border border-transparent rounded-md items-center hover:bg-blue-700 focus:bg-blue-700"
                            >
                                Get started now
                            </a>
                        </div>
                    </nav>
                )}
            </div>
        </header>
    );
}
