import { useLocation, useNavigate } from "react-router-dom";
import { useState } from "react";
import { GoogleGenerativeAI } from "@google/generative-ai";

export default function PractiseLession() {
    const location = useLocation();
    const navigate = useNavigate();
    const { fullLessonText, selectedLesson } = location.state || {};

    const [questions, setQuestions] = useState([]);
    const [currentQuestion, setCurrentQuestion] = useState(0);
    const [loading, setLoading] = useState(false);
    const [aiExplain, setAiExplain] = useState("");
    const [streaming, setStreaming] = useState(false);

    const genAI = new GoogleGenerativeAI("AIzaSyCau8VU_CqQ-ytLv5Yg22VSJE7PG_qmBRg");

    const generateQuiz = async () => {
        if (!fullLessonText) {
            setAiExplain("⚠️ Không có nội dung bài học để tạo quiz.");
            return;
        }

        try {
            setQuestions([]);
            setAiExplain("");
            setLoading(true);

            const model = genAI.getGenerativeModel({ model: "gemini-2.5-flash" });

            const prompt = `
Bạn là giáo viên Tin học.
Dựa trên nội dung bài học sau, hãy tạo ra **5 câu hỏi trắc nghiệm** phù hợp, mỗi câu có 4 lựa chọn A, B, C, D.
Nội dung bài học:
${fullLessonText}

Trả về đúng theo cấu trúc JSON sau:
[
  {
    "question": "Câu hỏi ...",
    "options": ["A. ...", "B. ...", "C. ...", "D. ..."],
    "answer": "B",
    "explanation": "Đáp án đúng là B vì ..."
  }
]
Không thêm văn bản ngoài JSON.
`;

            const result = await model.generateContentStream(prompt);
            let fullText = "";

            setStreaming(true);
            for await (const chunk of result.stream) {
                const part = chunk.text();
                if (part) fullText += part;
            }
            setStreaming(false);

            // Trích phần JSON ra
            const jsonStart = fullText.indexOf("[");
            const jsonEnd = fullText.lastIndexOf("]");
            const jsonText = fullText.substring(jsonStart, jsonEnd + 1);

            const parsed = JSON.parse(jsonText);
            setQuestions(parsed);
            setCurrentQuestion(0);
        } catch (err) {
            console.error("❌ Lỗi khi sinh quiz:", err);
            setAiExplain("⚠️ Lỗi khi sinh câu hỏi. Kiểm tra API key hoặc định dạng JSON.");
        } finally {
            setLoading(false);
        }
    };

    const handleSelect = (question, selectedLetter) => {
        if (question.userAnswer) return;
        question.userAnswer = selectedLetter;
        setQuestions([...questions]);

        const isCorrect = selectedLetter === question.answer;
        setAiExplain(
            isCorrect
                ? `✅ Chính xác! ${question.explanation}`
                : `❌ Sai rồi. ${question.explanation}`
        );
    };

    const getOptionLetter = (opt) => opt.trim().charAt(0).toUpperCase();

    const handleNext = () => {
        if (currentQuestion < questions.length - 1) {
            setCurrentQuestion((prev) => prev + 1);
            setAiExplain("");
        }
    };

    const handlePrev = () => {
        if (currentQuestion > 0) {
            setCurrentQuestion((prev) => prev - 1);
            setAiExplain("");
        }
    };

    return (
        <div className="p-8 bg-white min-h-screen">
            <h2 className="text-3xl font-bold text-green-700 mb-4">
                Luyện tập: {selectedLesson?.LessonTitle}
            </h2>

            {/*<div className="bg-gray-50 border border-gray-200 p-6 rounded-2xl shadow-inner whitespace-pre-wrap leading-relaxed text-gray-800 mb-8">*/}
            {/*    {fullLessonText || "Không có nội dung bài học."}*/}
            {/*</div>*/}

            <div className="p-6 bg-gray-50 min-h-screen flex flex-col items-center">
                <h1 className="text-2xl font-bold mb-4 text-blue-600">
                    🤖 Quiz AI (Gemini)
                </h1>

                <button
                    onClick={generateQuiz}
                    disabled={loading}
                    className="px-6 py-2 rounded-lg bg-blue-500 hover:bg-blue-600 text-white mb-6"
                >
                    {loading ? "⏳ Đang tạo câu hỏi..." : "✨ Tạo 5 câu trắc nghiệm từ bài học"}
                </button>

                {streaming && (
                    <p className="text-gray-500 animate-pulse">
                        Đang nhận dữ liệu từ Gemini...
                    </p>
                )}

                {/* Hiển thị từng câu hỏi */}
                {questions.length > 0 && (
                    <div className="w-full max-w-3xl space-y-6">
                        <div className="bg-white shadow p-6 rounded-lg">
                            <p className="font-semibold mb-2">
                                Câu {currentQuestion + 1}: {questions[currentQuestion].question}
                            </p>
                            <div className="grid grid-cols-1 gap-2">
                                {questions[currentQuestion].options.map((opt, j) => {
                                    const letter = getOptionLetter(opt);
                                    const q = questions[currentQuestion];
                                    const isSelected = q.userAnswer === letter;
                                    const isCorrect = q.answer === letter;

                                    let colorClass = "hover:bg-gray-100";
                                    if (q.userAnswer) {
                                        if (isCorrect) colorClass = "bg-green-100 border-green-500";
                                        else if (isSelected) colorClass = "bg-red-100 border-red-500";
                                        else colorClass = "opacity-70";
                                    }

                                    return (
                                        <button
                                            key={j}
                                            onClick={() => handleSelect(q, letter)}
                                            className={`border rounded-lg px-3 py-2 text-left transition ${colorClass}`}
                                        >
                                            {opt}
                                        </button>
                                    );
                                })}
                            </div>
                        </div>

                        {/* Giải thích */}
                        {aiExplain && (
                            <div className="bg-yellow-50 border-l-4 border-yellow-400 p-4 rounded-lg">
                                <p className="font-semibold text-yellow-700">🧠 Giải thích của AI:</p>
                                <p className="whitespace-pre-line mt-2 text-gray-700">{aiExplain}</p>
                            </div>
                        )}

                        {/* Phân trang câu hỏi */}
                        <div className="flex justify-between items-center mt-6">
                            <button
                                onClick={handlePrev}
                                disabled={currentQuestion === 0}
                                className="px-5 py-2 bg-green-200 hover:bg-green-300 rounded-xl disabled:opacity-50"
                            >
                                ◀ Câu trước
                            </button>
                            <span className="text-gray-700">
                Câu {currentQuestion + 1} / {questions.length}
              </span>
                            <button
                                onClick={handleNext}
                                disabled={currentQuestion === questions.length - 1}
                                className="px-5 py-2 bg-green-200 hover:bg-green-300 rounded-xl disabled:opacity-50"
                            >
                                Câu sau ▶
                            </button>
                        </div>

                        {/* Nút kết thúc */}
                        {currentQuestion === questions.length - 1 && (
                            <div className="mt-8 flex justify-center">
                                <button
                                    onClick={() => navigate("/home")}
                                    className="px-8 py-3 bg-gradient-to-r from-green-500 to-blue-500 text-white font-semibold rounded-2xl shadow-lg hover:from-green-600 hover:to-blue-600 transition-all"
                                >
                                    🎉 Hoàn thành bài luyện tập
                                </button>
                            </div>
                        )}
                    </div>
                )}
            </div>
        </div>
    );
}
