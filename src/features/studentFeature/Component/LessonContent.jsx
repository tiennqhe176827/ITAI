// import { useEffect, useState } from "react";
// import { GoogleGenerativeAI } from "@google/generative-ai";
// import axios from "axios";
// import ReactMarkdown from "react-markdown";
// import remarkGfm from "remark-gfm";
// import { useNavigate } from "react-router-dom";
// import TTSPlayer from "./TTSPlayer.jsx";
//
// export default function LessonContent({ selectedLesson }) {
//     const [lessonContents, setLessonContents] = useState([]);
//     const [currentPage, setCurrentPage] = useState(0);
//     const [aiExplanation, setAiExplanation] = useState("");
//     const [evaluation, setEvaluation] = useState("");
//     const [userInput, setUserInput] = useState("");
//     const [isAIProcessing, setIsAIProcessing] = useState(false);
//     const [isLoadingAI, setIsLoadingAI] = useState(false);
//
//     const navigate = useNavigate();
//     const genAI = new GoogleGenerativeAI("AIzaSyCau8VU_CqQ-ytLv5Yg22VSJE7PG_qmBRg");
//
//     useEffect(() => {
//         if (selectedLesson) {
//             axios
//                 .get(`http://127.0.0.1:8000/student/getLessonContents?lessonID=${selectedLesson.LessonID}`)
//                 .then((res) => setLessonContents(res.data))
//                 .catch((err) => console.error("Lỗi khi lấy nội dung bài học:", err));
//         }
//     }, [selectedLesson]);
//
//     useEffect(() => {
//         setUserInput("");
//         setEvaluation("");
//         setAiExplanation("");
//     }, [currentPage]);
//
//     // --- Gom nội dung bài học ---
//     const collectAllContent = (item) => {
//         if (!item) return "";
//         let text = "";
//         if (item.Title) text += `\n📘 ${item.Title}\n`;
//         if (item.Content) text += `${item.Content.replace(/<[^>]+>/g, "").trim()}\n`;
//         if (Array.isArray(item.children) && item.children.length > 0) {
//             item.children.forEach((child) => {
//                 text += collectAllContent(child);
//             });
//         }
//         return text;
//     };
//
//     const getFullLessonText = (contents) => {
//         if (!contents || contents.length === 0) return "";
//         return contents.map(collectAllContent).join("").trim();
//     };
//
//     const hasType = (item, types = []) => {
//         if (!item) return false;
//         if (types.includes(Number(item.ContentType))) return true;
//         if (Array.isArray(item.children)) return item.children.some((child) => hasType(child, types));
//         return false;
//     };
//
//     const hasOtherType = (item) => {
//         if (!item) return false;
//         const type = Number(item.ContentType);
//         if (type < 2 || type > 6) return true;
//         if (Array.isArray(item.children)) return item.children.some(hasOtherType);
//         return false;
//     };
//
//     const collectContentByType = (item, includeTypes = [], excludeTypes = []) => {
//         if (!item) return "";
//         const type = Number(item.ContentType);
//         let text = "";
//         if ((includeTypes.length && includeTypes.includes(type)) || (excludeTypes.length && !excludeTypes.includes(type))) {
//             if (item.Title) text += `Tiêu đề: ${item.Title}\n`;
//             if (item.Content) text += `Nội dung: ${item.Content}\n`;
//         }
//         if (Array.isArray(item.children)) {
//             item.children.forEach((child) => {
//                 text += collectContentByType(child, includeTypes, excludeTypes);
//             });
//         }
//         return text;
//     };
//
//     // --- Hàm stream AI với typing effect ---
//     const streamAI = async (prompt, setState) => {
//         setIsLoadingAI(true);
//         setState("");
//         setIsAIProcessing(true);
//         try {
//             const model = genAI.getGenerativeModel({ model: "gemini-2.5-flash" });
//             const result = await model.generateContentStream(prompt);
//             let fullText = "";
//             for await (const chunk of result.stream) {
//                 const chunkText = chunk.text();
//                 for (let i = 0; i < chunkText.length; i++) {
//                     fullText += chunkText[i];
//                     setState(fullText);
//                     await new Promise((r) => setTimeout(r, 1)); // 5ms per character
//                 }
//             }
//         } catch (err) {
//             console.error("Lỗi khi gọi Gemini:", err);
//             setState("⚠️ Xin lỗi, AI chưa thể hoàn thành phần này.");
//         } finally {
//             setIsLoadingAI(false);
//             setIsAIProcessing(false);
//         }
//     };
//
//     const explainWithGemini = async (item) => {
//         const contentForAI = collectContentByType(item, [], [2, 3, 4, 5, 6]);
//         const prompt = `
// Bạn là một giáo viên Tin học thân thiện.
// Hãy giảng dễ hiểu và sinh động ,ngắn gọn khoảng 1 đoạn văn nhỏ với nội dung sau:
// ${contentForAI}
//         `;
//         await streamAI(prompt, setAiExplanation);
//     };
//
//     const evaluateAnswer = async (item, answer) => {
//         if (!answer.trim()) {
//             alert("Vui lòng nhập nội dung để AI đánh giá!");
//             return;
//         }
//         const contentForAI = collectContentByType(item, [2, 3, 4, 5, 6], []);
//         const prompt = `
// Bạn là một giáo viên Tin học.
// Hãy đánh giá câu trả lời của học sinh và trả về **Markdown**:
// ${contentForAI}
// Câu trả lời của học sinh: ${answer}
//         `;
//         await streamAI(prompt, setEvaluation);
//     };
//
//
//
//     const playTTS = async (text) => {
//         if (!text) return;
//         try {
//             const formData = new FormData();
//             formData.append("text", text); // gửi dưới dạng form-data
//
//             const response = await axios.post(
//                 "http://127.0.0.1:8000/tts",
//                 formData,
//                 { responseType: "blob" } // nhận về file âm thanh
//             );
//
//             const audioUrl = URL.createObjectURL(new Blob([response.data], { type: "audio/wav" }));
//             const audio = new Audio(audioUrl);
//             audio.play();
//             audio.onended = () => URL.revokeObjectURL(audioUrl);
//         } catch (err) {
//             console.error("Lỗi khi gọi TTS:", err);
//             alert("Không thể phát âm thanh!");
//         }
//     };
//
//
//
//     if (!selectedLesson)
//         return (
//             <div className="flex flex-col items-center justify-center h-full text-gray-600 text-lg">
//                 <span className="text-4xl mb-4">👋</span>
//                 <p>Chọn một bài học ở danh sách bên trái để xem nội dung nhé!</p>
//             </div>
//         );
//
//     const currentItem = lessonContents[currentPage];
//     if (!currentItem) return <p className="text-gray-500 italic">Đang tải nội dung...</p>;
//
//     const showInputBox = hasType(currentItem, [2, 3, 4, 5, 6]);
//     const showAIBtn = hasOtherType(currentItem) || !showInputBox;
//
//     const renderContent = (item, level = 0) => (
//         <div key={item.ContentID} className={`ml-${level * 4} mt-4`}>
//             {item.Title && (
//                 <h5 className="font-semibold text-green-700 text-lg mb-2">
//                     {item.Label ? `${item.Label} ` : ""}{item.Title}
//                 </h5>
//             )}
//             {item.Content && (
//                 <div className="text-gray-800 leading-relaxed" dangerouslySetInnerHTML={{ __html: item.Content }} />
//             )}
//             {Array.isArray(item.children) && item.children.map((child) => renderContent(child, level + 1))}
//         </div>
//     );
//
//     const markdownComponents = {
//         p: ({ node, ...props }) => <p className="text-gray-800 leading-relaxed mb-2" {...props} />,
//         h1: ({ node, ...props }) => <h1 className="text-2xl font-bold mb-2 text-green-700" {...props} />,
//         h2: ({ node, ...props }) => <h2 className="text-xl font-semibold mb-2 text-green-700" {...props} />,
//         strong: ({ node, ...props }) => <strong className="font-bold text-green-700" {...props} />,
//         em: ({ node, ...props }) => <em className="italic" {...props} />,
//         ul: ({ node, ...props }) => <ul className="list-disc ml-6 mb-2" {...props} />,
//         ol: ({ node, ...props }) => <ol className="list-decimal ml-6 mb-2" {...props} />,
//         table: ({ node, ...props }) => <table className="border border-gray-300 mb-2" {...props} />,
//         th: ({ node, ...props }) => <th className="border border-gray-300 px-2 py-1 bg-gray-100" {...props} />,
//         td: ({ node, ...props }) => <td className="border border-gray-300 px-2 py-1" {...props} />,
//     };
//
//     return (
//         <div className="ml-72 p-8 overflow-auto bg-gradient-to-tr from-white via-green-50 to-blue-50 min-h-screen">
//             <div className="bg-white rounded-3xl shadow-lg p-8 border border-gray-200">
//                 <h3 className="text-3xl font-extrabold text-green-700 mb-6 text-left">
//                     {selectedLesson.LessonTitle}
//                 </h3>
//
//                 <div className="text-left mb-8">{renderContent(currentItem)}</div>
//
//                 {showAIBtn && (
//                     <div className="mb-4">
//                         <button
//                             onClick={() => explainWithGemini(currentItem)}
//                             className="px-6 py-2 bg-green-600 hover:bg-green-700 text-white rounded-xl shadow-md"
//                             disabled={isAIProcessing}
//                         >
//                             🎓 Giảng bằng AI
//                         </button>
//                     </div>
//                 )}
//
//                 {(isLoadingAI || aiExplanation) && (
//                     <div className="mt-6 p-6 rounded-2xl bg-green-50 border border-green-200 shadow-inner text-left">
//                         <h4 className="font-bold text-green-700 mb-3">🤖 Giảng viên AI:</h4>
//                         {isLoadingAI && !aiExplanation ? (
//                             <p className="text-gray-500 italic">AI đang xử lý, chờ xíu nhé...</p>
//                         ) : (
//                             <>
//                                 <ReactMarkdown remarkPlugins={[remarkGfm]} components={markdownComponents}>
//                                     {aiExplanation}
//                                 </ReactMarkdown>
//                                 {aiExplanation && (
//                                     <div className="mt-3">
//                                         <TTSPlayer text={aiExplanation} />
//                                     </div>
//                                 )}
//
//                             </>
//                         )}
//                     </div>
//                 )}
//
//                 {showInputBox && (
//                     <div className="mt-8 p-6 rounded-2xl bg-blue-50 border border-blue-200 shadow-inner text-left">
//                         <h4 className="font-bold text-blue-700 mb-3">📝 Đánh giá câu trả lời</h4>
//                         <textarea
//                             value={userInput}
//                             onChange={(e) => setUserInput(e.target.value)}
//                             placeholder="Nhập câu trả lời hoặc câu hỏi của bạn tại đây..."
//                             className="w-full p-3 border border-blue-300 rounded-xl focus:ring focus:ring-blue-100 mb-3"
//                             rows={4}
//                         />
//                         <button
//                             onClick={() => evaluateAnswer(currentItem, userInput)}
//                             className="px-5 py-2 bg-blue-600 hover:bg-blue-700 text-white rounded-xl shadow-md"
//                             disabled={isAIProcessing}
//                         >
//                             💬 Gửi cho AI đánh giá
//                         </button>
//
//                         {evaluation && (
//                             <div className="mt-4 p-4 bg-white border border-blue-100 rounded-xl">
//                                 <h5 className="font-semibold text-blue-700 mb-2">Đánh giá của AI:</h5>
//                                 <ReactMarkdown remarkPlugins={[remarkGfm]} components={markdownComponents}>
//                                     {evaluation}
//                                 </ReactMarkdown>
//                                 <div className="mt-3">
//                                     <TTSPlayer text={evaluation} />
//                                 </div>
//                             </div>
//                         )}
//
//                     </div>
//                 )}
//
//                 <div className="mt-10 flex justify-between items-center">
//                     <button
//                         onClick={() => setCurrentPage((p) => Math.max(p - 1, 0))}
//                         disabled={currentPage === 0 || isAIProcessing}
//                         className="px-5 py-2 bg-green-200 hover:bg-green-300 rounded-xl disabled:opacity-50"
//                     >
//                         ◀ Trước
//                     </button>
//                     <span className="text-gray-700">
//                         Mục {currentPage + 1} / {lessonContents.length}
//                     </span>
//                     <button
//                         onClick={() => setCurrentPage((p) => Math.min(p + 1, lessonContents.length - 1))}
//                         disabled={currentPage === lessonContents.length - 1 || isAIProcessing}
//                         className="px-5 py-2 bg-green-200 hover:bg-green-300 rounded-xl disabled:opacity-50"
//                     >
//                         Sau ▶
//                     </button>
//                 </div>
//
//                 {currentPage === lessonContents.length - 1 && (
//                     <div className="mt-6 flex justify-center">
//                         <button
//                             onClick={() => {
//                                 const fullLessonText = getFullLessonText(lessonContents);
//                                 navigate("/pratiseLession", {
//                                     state: { fullLessonText, lessonContents, selectedLesson },
//                                 });
//                             }}
//                             className="px-8 py-3 bg-gradient-to-r from-green-500 to-blue-500 text-white font-semibold rounded-2xl shadow-lg hover:from-green-600 hover:to-blue-600 transition-all"
//                         >
//                             🚀 Sang phần luyện tập
//                         </button>
//                     </div>
//                 )}
//             </div>
//         </div>
//     );
// }


import { useEffect, useState } from "react";
import { GoogleGenerativeAI } from "@google/generative-ai";
import axios from "axios";
import ReactMarkdown from "react-markdown";
import remarkGfm from "remark-gfm";
import { useNavigate } from "react-router-dom";
import TTSPlayer from "./TTSPlayer.jsx";

export default function LessonContent({ selectedLesson }) {
    const [lessonContents, setLessonContents] = useState([]);
    const [currentPage, setCurrentPage] = useState(0);
    const [aiExplanation, setAiExplanation] = useState("");
    const [evaluation, setEvaluation] = useState("");
    const [userInput, setUserInput] = useState("");
    const [isAIProcessing, setIsAIProcessing] = useState(false);
    const [isLoadingAI, setIsLoadingAI] = useState(false);

    // 👉 Thêm state cho phần tạo ảnh minh họa
    const [illustrationPrompt, setIllustrationPrompt] = useState("");
    const [illustrationImage, setIllustrationImage] = useState("");
    const [isLoadingImage, setIsLoadingImage] = useState(false);
    const [imageError, setImageError] = useState("");

    const navigate = useNavigate();
    const genAI = new GoogleGenerativeAI("AIzaSyCau8VU_CqQ-ytLv5Yg22VSJE7PG_qmBRg");
    const HF_TOKEN = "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";

    useEffect(() => {
        if (selectedLesson) {
            axios
                .get(`http://127.0.0.1:8000/student/getLessonContents?lessonID=${selectedLesson.LessonID}`)
                .then((res) => setLessonContents(res.data))
                .catch((err) => console.error("Lỗi khi lấy nội dung bài học:", err));
        }
    }, [selectedLesson]);

    useEffect(() => {
        setUserInput("");
        setEvaluation("");
        setAiExplanation("");
        setIllustrationPrompt("");
        setIllustrationImage("");
    }, [currentPage]);

    // --- Gom nội dung bài học ---
    const collectAllContent = (item) => {
        if (!item) return "";
        let text = "";
        if (item.Title) text += `\n📘 ${item.Title}\n`;
        if (item.Content) text += `${item.Content.replace(/<[^>]+>/g, "").trim()}\n`;
        if (Array.isArray(item.children) && item.children.length > 0) {
            item.children.forEach((child) => {
                text += collectAllContent(child);
            });
        }
        return text;
    };

    const getFullLessonText = (contents) => {
        if (!contents || contents.length === 0) return "";
        return contents.map(collectAllContent).join("").trim();
    };

    const hasType = (item, types = []) => {
        if (!item) return false;
        if (types.includes(Number(item.ContentType))) return true;
        if (Array.isArray(item.children)) return item.children.some((child) => hasType(child, types));
        return false;
    };

    const hasOtherType = (item) => {
        if (!item) return false;
        const type = Number(item.ContentType);
        if (type < 2 || type > 6) return true;
        if (Array.isArray(item.children)) return item.children.some(hasOtherType);
        return false;
    };

    const collectContentByType = (item, includeTypes = [], excludeTypes = []) => {
        if (!item) return "";
        const type = Number(item.ContentType);
        let text = "";
        if ((includeTypes.length && includeTypes.includes(type)) || (excludeTypes.length && !excludeTypes.includes(type))) {
            if (item.Title) text += `Tiêu đề: ${item.Title}\n`;
            if (item.Content) text += `Nội dung: ${item.Content}\n`;
        }
        if (Array.isArray(item.children)) {
            item.children.forEach((child) => {
                text += collectContentByType(child, includeTypes, excludeTypes);
            });
        }
        return text;
    };

    // --- Hàm stream AI ---
    const streamAI = async (prompt, setState) => {
        setIsLoadingAI(true);
        setState("");
        setIsAIProcessing(true);
        try {
            const model = genAI.getGenerativeModel({ model: "gemini-2.5-flash" });
            const result = await model.generateContentStream(prompt);
            let fullText = "";
            for await (const chunk of result.stream) {
                const chunkText = chunk.text();
                for (let i = 0; i < chunkText.length; i++) {
                    fullText += chunkText[i];
                    setState(fullText);
                    await new Promise((r) => setTimeout(r, 1));
                }
            }
        } catch (err) {
            console.error("Lỗi khi gọi Gemini:", err);
            setState("⚠️ Xin lỗi, AI chưa thể hoàn thành phần này.");
        } finally {
            setIsLoadingAI(false);
            setIsAIProcessing(false);
        }
    };

    const explainWithGemini = async (item) => {
        const contentForAI = collectContentByType(item, [], [2, 3, 4, 5, 6]);
        const prompt = `
Bạn là một giáo viên Tin học thân thiện.
Hãy giảng dễ hiểu và sinh động, ngắn gọn khoảng 1 đoạn văn nhỏ với nội dung sau:
${contentForAI}
        `;
        await streamAI(prompt, setAiExplanation);
    };

    const evaluateAnswer = async (item, answer) => {
        if (!answer.trim()) {
            alert("Vui lòng nhập nội dung để AI đánh giá!");
            return;
        }
        const contentForAI = collectContentByType(item, [2, 3, 4, 5, 6], []);
        const prompt = `
Bạn là một giáo viên Tin học.
Hãy đánh giá câu trả lời của học sinh và trả về **Markdown**:
${contentForAI}
Câu trả lời của học sinh: ${answer}
        `;
        await streamAI(prompt, setEvaluation);
    };

    // --- ✅ Hàm tạo hình minh họa ---
    const generateIllustration = async () => {
        setIsLoadingImage(true);
        setImageError("");
        setIllustrationImage("");
        try {
            const lessonText = getFullLessonText(lessonContents);
            const model = genAI.getGenerativeModel({ model: "gemini-2.5-flash" });

            const promptReq = `
Tạo một prompt ngắn tiếng Anh mô tả hình ảnh minh họa phù hợp, sinh động và trực quan cho nội dung bài học sau:
${lessonText}
Chỉ trả về prompt miêu tả ảnh, không cần giải thích thêm.
            `;

            const result = await model.generateContent(promptReq);
            const genPrompt = result.response.text().trim();
            setIllustrationPrompt(genPrompt);

            // Gọi Hugging Face API để sinh ảnh
            const resp = await fetch(
                "https://api-inference.huggingface.co/models/stabilityai/stable-diffusion-xl-base-1.0",
                {
                    method: "POST",
                    headers: {
                        Authorization: `Bearer ${HF_TOKEN}`,
                        "Content-Type": "application/json",
                    },
                    body: JSON.stringify({ inputs: genPrompt }),
                }
            );

            if (!resp.ok) {
                const errText = await resp.text();
                setImageError("Lỗi API: " + errText);
                setIsLoadingImage(false);
                return;
            }

            const buffer = await resp.arrayBuffer();
            const base64 = btoa(
                new Uint8Array(buffer).reduce((data, byte) => data + String.fromCharCode(byte), "")
            );
            setIllustrationImage(`data:image/png;base64,${base64}`);
        } catch (err) {
            console.error("Lỗi khi tạo hình minh họa:", err);
            setImageError("Không thể tạo hình ảnh minh họa!");
        } finally {
            setIsLoadingImage(false);
        }
    };

    const playTTS = async (text) => {
        if (!text) return;
        try {
            const formData = new FormData();
            formData.append("text", text);
            const response = await axios.post("http://127.0.0.1:8000/tts", formData, { responseType: "blob" });
            const audioUrl = URL.createObjectURL(new Blob([response.data], { type: "audio/wav" }));
            const audio = new Audio(audioUrl);
            audio.play();
            audio.onended = () => URL.revokeObjectURL(audioUrl);
        } catch (err) {
            console.error("Lỗi khi gọi TTS:", err);
            alert("Không thể phát âm thanh!");
        }
    };

    if (!selectedLesson)
        return (
            <div className="flex flex-col items-center justify-center h-full text-gray-600 text-lg">
                <span className="text-4xl mb-4">👋</span>
                <p>Chọn một bài học ở danh sách bên trái để xem nội dung nhé!</p>
            </div>
        );

    const currentItem = lessonContents[currentPage];
    if (!currentItem) return <p className="text-gray-500 italic">Đang tải nội dung...</p>;

    const showInputBox = hasType(currentItem, [2, 3, 4, 5, 6]);
    const showAIBtn = hasOtherType(currentItem) || !showInputBox;

    const renderContent = (item, level = 0) => (
        <div key={item.ContentID} className={`ml-${level * 4} mt-4`}>
            {item.Title && (
                <h5 className="font-semibold text-green-700 text-lg mb-2">
                    {item.Label ? `${item.Label} ` : ""}{item.Title}
                </h5>
            )}
            {item.Content && (
                <div className="text-gray-800 leading-relaxed" dangerouslySetInnerHTML={{ __html: item.Content }} />
            )}
            {Array.isArray(item.children) && item.children.map((child) => renderContent(child, level + 1))}
        </div>
    );

    const markdownComponents = {
        p: ({ node, ...props }) => <p className="text-gray-800 leading-relaxed mb-2" {...props} />,
        h1: ({ node, ...props }) => <h1 className="text-2xl font-bold mb-2 text-green-700" {...props} />,
        h2: ({ node, ...props }) => <h2 className="text-xl font-semibold mb-2 text-green-700" {...props} />,
        strong: ({ node, ...props }) => <strong className="font-bold text-green-700" {...props} />,
        em: ({ node, ...props }) => <em className="italic" {...props} />,
        ul: ({ node, ...props }) => <ul className="list-disc ml-6 mb-2" {...props} />,
        ol: ({ node, ...props }) => <ol className="list-decimal ml-6 mb-2" {...props} />,
    };

    return (
        <div className="ml-72 p-8 overflow-auto bg-gradient-to-tr from-white via-green-50 to-blue-50 min-h-screen">
            <div className="bg-white rounded-3xl shadow-lg p-8 border border-gray-200">
                <h3 className="text-3xl font-extrabold text-green-700 mb-6 text-left">
                    {selectedLesson.LessonTitle}
                </h3>

                <div className="text-left mb-8">{renderContent(currentItem)}</div>


                <div className="mb-4 flex gap-3">
                    {showAIBtn && (
                        <button
                            onClick={() => explainWithGemini(currentItem)}
                            className="px-6 py-2 bg-green-600 hover:bg-green-700 text-white rounded-xl shadow-md"
                            disabled={isAIProcessing}
                        >
                            🎓 Giảng bằng AI
                        </button>
                    )}

                    <button
                        onClick={generateIllustration}
                        className="px-6 py-2 bg-pink-500 hover:bg-pink-600 text-white rounded-xl shadow-md"
                        disabled={isLoadingImage}
                    >
                        📷 Xem hình ảnh minh họa
                    </button>
                </div>

                {isLoadingImage && <p className="text-gray-500 italic mt-2">Đang tạo hình ảnh minh họa...</p>}
                {imageError && <p className="text-red-500 mt-2">{imageError}</p>}
                {illustrationImage && (
                    <div className="mt-6 text-center">
                        <p className="text-gray-600 italic mb-2">Mô tả hình ảnh: {illustrationPrompt}</p>
                        <img
                            src={illustrationImage}
                            alt="Hình minh họa"
                            className="rounded-2xl shadow-md mx-auto max-w-[80%]"
                        />
                    </div>
                )}

                {(isLoadingAI || aiExplanation) && (
                    <div className="mt-6 p-6 rounded-2xl bg-green-50 border border-green-200 shadow-inner text-left">
                        <h4 className="font-bold text-green-700 mb-3">🤖 Giảng viên AI:</h4>
                        {isLoadingAI && !aiExplanation ? (
                            <p className="text-gray-500 italic">AI đang xử lý, chờ xíu nhé...</p>
                        ) : (
                            <>
                                <ReactMarkdown remarkPlugins={[remarkGfm]} components={markdownComponents}>
                                    {aiExplanation}
                                </ReactMarkdown>
                                {aiExplanation && (
                                    <div className="mt-3">
                                        <TTSPlayer text={aiExplanation} />
                                    </div>
                                )}
                            </>
                        )}
                    </div>
                )}

                {showInputBox && (
                    <div className="mt-8 p-6 rounded-2xl bg-blue-50 border border-blue-200 shadow-inner text-left">
                        <h4 className="font-bold text-blue-700 mb-3">📝 Đánh giá câu trả lời</h4>
                        <textarea
                            value={userInput}
                            onChange={(e) => setUserInput(e.target.value)}
                            placeholder="Nhập câu trả lời hoặc câu hỏi của bạn tại đây..."
                            className="w-full p-3 border border-blue-300 rounded-xl focus:ring focus:ring-blue-100 mb-3"
                            rows={4}
                        />
                        <button
                            onClick={() => evaluateAnswer(currentItem, userInput)}
                            className="px-5 py-2 bg-blue-600 hover:bg-blue-700 text-white rounded-xl shadow-md"
                            disabled={isAIProcessing}
                        >
                            💬 Gửi cho AI đánh giá
                        </button>

                        {evaluation && (
                            <div className="mt-4 p-4 bg-white border border-blue-100 rounded-xl">
                                <h5 className="font-semibold text-blue-700 mb-2">Đánh giá của AI:</h5>
                                <ReactMarkdown remarkPlugins={[remarkGfm]} components={markdownComponents}>
                                    {evaluation}
                                </ReactMarkdown>
                                <div className="mt-3">
                                    <TTSPlayer text={evaluation} />
                                </div>
                            </div>
                        )}
                    </div>
                )}

                <div className="mt-10 flex justify-between items-center">
                    <button
                        onClick={() => setCurrentPage((p) => Math.max(p - 1, 0))}
                        disabled={currentPage === 0 || isAIProcessing}
                        className="px-5 py-2 bg-green-200 hover:bg-green-300 rounded-xl disabled:opacity-50"
                    >
                        ◀ Trước
                    </button>
                    <span className="text-gray-700">
                        Mục {currentPage + 1} / {lessonContents.length}
                    </span>
                    <button
                        onClick={() => setCurrentPage((p) => Math.min(p + 1, lessonContents.length - 1))}
                        disabled={currentPage === lessonContents.length - 1 || isAIProcessing}
                        className="px-5 py-2 bg-green-200 hover:bg-green-300 rounded-xl disabled:opacity-50"
                    >
                        Sau ▶
                    </button>
                </div>

                {currentPage === lessonContents.length - 1 && (
                    <div className="mt-6 flex justify-center">
                        <button
                            onClick={() => {
                                const fullLessonText = getFullLessonText(lessonContents);
                                navigate("/pratiseLession", {
                                    state: { fullLessonText, lessonContents, selectedLesson },
                                });
                            }}
                            className="px-8 py-3 bg-gradient-to-r from-green-500 to-blue-500 text-white font-semibold rounded-2xl shadow-lg hover:from-green-600 hover:to-blue-600 transition-all"
                        >
                            🚀 Sang phần luyện tập
                        </button>
                    </div>
                )}
            </div>
        </div>
    );
}
