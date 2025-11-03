// // C:\Users\nqt00\Desktop\itat-fe\src\features\studentFeature\Component\LessionList.jsx
// import { useEffect, useState } from "react";
// import { useLocation } from "react-router-dom";
// import axios from "axios";
// import { FiChevronDown, FiChevronRight, FiBookOpen } from "react-icons/fi";
//
// export default function LessonList() {
//     const location = useLocation();
//     const { courseID } = location.state || {};
//     const [chapters, setChapters] = useState([]);
//     const [expandedChapters, setExpandedChapters] = useState({});
//     const [selectedLesson, setSelectedLesson] = useState(null);
//     const [lessonContents, setLessonContents] = useState([]);
//
//     useEffect(() => {
//         if (courseID) {
//             axios
//                 .get(`http://127.0.0.1:8000/student/getAllChapterWithLesson?courseID=${courseID}`)
//                 .then((res) => setChapters(res.data))
//                 .catch((err) => console.error("Lỗi khi lấy dữ liệu:", err));
//         }
//     }, [courseID]);
//
//     const toggleChapter = (chapterID) => {
//         setExpandedChapters((prev) => ({
//             ...prev,
//             [chapterID]: !prev[chapterID],
//         }));
//     };
//
//     const handleLessonClick = async (lesson) => {
//         setSelectedLesson(lesson);
//         try {
//             const res = await axios.get(
//                 `http://127.0.0.1:8000/student/getLessonContents?lessonID=${lesson.LessonID}`
//             );
//             setLessonContents(res.data);
//         } catch (err) {
//             console.error("Lỗi khi lấy nội dung bài học:", err);
//             setLessonContents([]);
//         }
//     };
//
//     return (
//         <div className="flex h-screen">
//             {/* Sidebar */}
//             <div className="fixed top-0 left-0 h-full w-72 bg-gradient-to-b from-white via-pink-100 to-green-100 text-gray-800 shadow-lg p-5 overflow-y-auto z-20">
//                 <div className="flex items-center gap-3 mb-6">
//                     <div className="bg-white p-2 rounded-full shadow-inner">
//                         <FiBookOpen className="text-green-500 text-2xl" />
//                     </div>
//                     <h2 className="text-xl font-extrabold tracking-wide">Danh sách chương</h2>
//                 </div>
//
//                 {chapters.map((chapter) => (
//                     <div
//                         key={chapter.ChapterID}
//                         className="mb-3 bg-white/20 rounded-xl transition-transform duration-300 transform hover:scale-105 hover:shadow-lg min-h-[120px]"
//                     >
//                         <div
//                             onClick={() => toggleChapter(chapter.ChapterID)}
//                             className="flex justify-between items-center px-4 py-3 cursor-pointer font-semibold text-[0.75rem] break-words overflow-hidden transition-all duration-300 hover:bg-yellow-100 hover:scale-105 hover:text-yellow-600 min-h-[60px]"
//                             style={{ lineHeight: "1.25rem", maxHeight: "4.5rem" }}
//                         >
//                             <span className="font-bold text-yellow-600">{chapter.ChapterTitle}</span>
//                             {expandedChapters[chapter.ChapterID] ? (
//                                 <FiChevronDown className="text-yellow-600 text-xl transition-transform duration-300 rotate-180" />
//                             ) : (
//                                 <FiChevronRight className="text-yellow-600 text-xl transition-transform duration-300" />
//                             )}
//                         </div>
//
//                         <div
//                             className={`overflow-hidden transition-[max-height] duration-500 ease-in-out ${
//                                 expandedChapters[chapter.ChapterID] ? "max-h-96" : "max-h-0"
//                             }`}
//                         >
//                             <ul className="bg-white/10 rounded-b-xl pl-6 pr-3 py-2 text-sm space-y-1 break-words">
//                                 {chapter.Lessons.length > 0 ? (
//                                     chapter.Lessons.map((lesson) => (
//                                         <li
//                                             key={lesson.LessonID}
//                                             className={`flex items-start gap-2 p-2 rounded-md cursor-pointer transition-all duration-300 transform hover:scale-105 ${
//                                                 selectedLesson?.LessonID === lesson.LessonID
//                                                     ? "bg-green-300 text-white font-bold shadow-inner"
//                                                     : "hover:bg-green-200/50 hover:text-gray-800"
//                                             }`}
//                                             onClick={() => handleLessonClick(lesson)}
//                                             style={{ lineHeight: "1.25rem" }}
//                                         >
//                                             <span className="text-orange-400 text-lg">📌</span>
//                                             <span className="text-[0.75rem] break-words">{lesson.LessonTitle}</span>
//                                         </li>
//                                     ))
//                                 ) : (
//                                     <li className="italic text-gray-400 text-[0.75rem]">Chưa có bài học</li>
//                                 )}
//                             </ul>
//                         </div>
//                     </div>
//                 ))}
//             </div>
//
//             {/* Main content */}
//             <div className="flex-1 pl-80 pr-8 py-8 overflow-auto bg-gradient-to-tr from-white via-green-50 to-blue-50">
//                 {selectedLesson ? (
//                     <div className="rounded-3xl shadow-lg p-8 border border-gray-200 bg-white transition-all duration-500">
//                         <h3 className="text-3xl font-extrabold text-green-700 mb-6 text-left">
//                             {selectedLesson.LessonTitle}
//                         </h3>
//
//                         {lessonContents.length > 0 ? (
//                             <div className="space-y-4 text-left">
//                                 {lessonContents.map((item) => (
//                                     <LessonContentItem key={item.ContentID} item={item} level={0} />
//                                 ))}
//                             </div>
//                         ) : (
//                             <p className="text-gray-500 italic text-left">Chưa có nội dung bài học.</p>
//                         )}
//                     </div>
//                 ) : (
//                     <div className="flex flex-col items-center justify-center h-full text-gray-600 text-lg">
//                         <span className="text-4xl mb-4">👋</span>
//                         <p>Chọn một bài học ở danh sách bên trái để xem nội dung nhé!</p>
//                     </div>
//                 )}
//             </div>
//
//         </div>
//     );
// }
//
// // ✅ Component hiển thị đệ quy nội dung (không đánh số)
// function LessonContentItem({ item, level }) {
//     return (
//         <div className={`ml-${level * 4} border-l-2 border-green-300 pl-4`}>
//             <h4 className="font-semibold text-green-700 text-lg mb-1">{item.Title}</h4>
//             {item.Content && (
//                 <div
//                     className="text-gray-800 text-base leading-relaxed mb-2"
//                     dangerouslySetInnerHTML={{ __html: item.Content }}
//                 />
//             )}
//             {item.children && item.children.length > 0 && (
//                 <div className="mt-2 space-y-2">
//                     {item.children.map((child) => (
//                         <LessonContentItem
//                             key={child.ContentID}
//                             item={child}
//                             level={level + 1}
//                         />
//                     ))}
//                 </div>
//             )}
//         </div>
//     );
// }
// src/features/studentFeature/components/LessonList.jsx
import { useEffect, useState } from "react";
import axios from "axios";
import { FiChevronDown, FiChevronRight, FiBookOpen } from "react-icons/fi";

export default function LessonList({ courseID, onSelectLesson }) {
    const [chapters, setChapters] = useState([]);
    const [expandedChapters, setExpandedChapters] = useState({});
    const [selectedLesson, setSelectedLesson] = useState(null);

    useEffect(() => {
        if (courseID) {
            axios
                .get(`http://127.0.0.1:8000/student/getAllChapterWithLesson?courseID=${courseID}`)
                .then((res) => setChapters(res.data))
                .catch((err) => console.error("Lỗi khi lấy dữ liệu:", err));
        }
    }, [courseID]);

    const toggleChapter = (chapterID) => {
        setExpandedChapters((prev) => ({
            ...prev,
            [chapterID]: !prev[chapterID],
        }));
    };

    const handleLessonClick = (lesson) => {
        setSelectedLesson(lesson);
        onSelectLesson(lesson);
    };

    return (
        <div className="fixed top-0 left-0 h-full w-72 bg-gradient-to-b from-white via-pink-100 to-green-100 text-gray-800 shadow-lg p-5 overflow-y-auto z-20">
            <div className="flex items-center gap-3 mb-6">
                <div className="bg-white p-2 rounded-full shadow-inner">
                    <FiBookOpen className="text-green-500 text-2xl" />
                </div>
                <h2 className="text-xl font-extrabold tracking-wide">Danh sách chương</h2>
            </div>

            {chapters.map((chapter) => (
                <div
                    key={chapter.ChapterID}
                    className="mb-3 bg-white/20 rounded-xl transition-transform duration-300 transform hover:scale-105 hover:shadow-lg"
                >
                    <div
                        onClick={() => toggleChapter(chapter.ChapterID)}
                        className="flex justify-between items-center px-4 py-3 cursor-pointer font-semibold text-[0.75rem] break-words overflow-hidden transition-all duration-300 hover:bg-yellow-100 hover:text-yellow-600"
                    >
                        <span className="font-bold text-yellow-600">{chapter.ChapterTitle}</span>
                        {expandedChapters[chapter.ChapterID] ? (
                            <FiChevronDown className="text-yellow-600 text-xl" />
                        ) : (
                            <FiChevronRight className="text-yellow-600 text-xl" />
                        )}
                    </div>

                    {expandedChapters[chapter.ChapterID] && (
                        <ul className="bg-white/10 rounded-b-xl pl-6 pr-3 py-2 text-sm space-y-1">
                            {chapter.Lessons.length > 0 ? (
                                chapter.Lessons.map((lesson) => (
                                    <li
                                        key={lesson.LessonID}
                                        className={`p-2 rounded-md cursor-pointer transition-all ${
                                            selectedLesson?.LessonID === lesson.LessonID
                                                ? "bg-green-300 text-white font-bold"
                                                : "hover:bg-green-200/50 hover:text-gray-800"
                                        }`}
                                        onClick={() => handleLessonClick(lesson)}
                                    >
                                        📌 {lesson.LessonTitle}
                                    </li>
                                ))
                            ) : (
                                <li className="italic text-gray-400 text-[0.75rem]">
                                    Chưa có bài học
                                </li>
                            )}
                        </ul>
                    )}
                </div>
            ))}
        </div>
    );
}
