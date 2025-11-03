import { useState, useRef, useEffect } from "react";
import axios from "axios";

export default function TTSPlayer({ text }) {
    const [audioUrl, setAudioUrl] = useState(null);
    const [audioFile, setAudioFile] = useState(null);
    const [isPlaying, setIsPlaying] = useState(false);
    const [duration, setDuration] = useState(0);
    const [currentTime, setCurrentTime] = useState(0);
    const [status, setStatus] = useState(""); // trạng thái thông báo
    const audioRef = useRef(null);

    // --- Gọi API TTS ---
    const fetchAudio = async () => {
        if (!text?.trim()) return;
        try {
            setStatus("🎵 Hãy chờ một chút, AI đang tạo âm thanh..."); // thông báo chờ
            const formData = new FormData();
            formData.append("text", text);
            const res = await axios.post("http://127.0.0.1:8000/tts", formData, {
                responseType: "blob",
            });

            const contentDisp = res.headers["content-disposition"];
            let filename = "tts.wav";
            if (contentDisp) {
                const match = contentDisp.match(/filename=\"(.+)\"/);
                if (match) filename = match[1];
            }
            setAudioFile(filename);

            const blob = new Blob([res.data], { type: "audio/wav" });
            const url = URL.createObjectURL(blob);
            setAudioUrl(url);
            setStatus("✅ Âm thanh đã sẵn sàng để nghe!"); // thông báo xong
        } catch (err) {
            console.error("Lỗi gọi TTS:", err);
            setStatus("⚠️ Không thể tạo âm thanh!");
        }
    };

    // --- Các hành động điều khiển ---
    const handlePlay = () => { audioRef.current.play(); setIsPlaying(true); };
    const handlePause = () => { audioRef.current.pause(); setIsPlaying(false); };
    const handleStop = () => {
        audioRef.current.pause();
        audioRef.current.currentTime = 0;
        setIsPlaying(false);
    };
    const handleSeek = (e) => {
        const newTime = parseFloat(e.target.value);
        audioRef.current.currentTime = newTime;
        setCurrentTime(newTime);
    };

    // --- Cleanup khi đổi trang ---
    useEffect(() => {
        return () => {
            if (audioUrl) URL.revokeObjectURL(audioUrl);
            if (audioFile) {
                const f = new FormData();
                f.append("filename", audioFile);
                axios.post("http://127.0.0.1:8000/tts/delete", f).catch(console.error);
            }
        };
    }, [audioUrl, audioFile]);

    return (
        <div className="mt-4 p-4 border rounded-2xl bg-gray-50 shadow-sm">
            <button
                onClick={fetchAudio}
                className="px-4 py-2 bg-blue-500 text-white rounded-lg hover:bg-blue-600"
            >
                🔊 Đọc nội dung bằng AI
            </button>

            {/* Thông báo trạng thái */}
            {status && (
                <p className="mt-2 text-sm text-gray-700">{status}</p>
            )}

            {audioUrl && (
                <>
                    <audio
                        ref={audioRef}
                        src={audioUrl}
                        onLoadedMetadata={() => setDuration(audioRef.current.duration)}
                        onTimeUpdate={() => setCurrentTime(audioRef.current.currentTime)}
                        onEnded={() => setIsPlaying(false)}
                    />

                    <div className="flex items-center gap-2 mt-3">
                        <button
                            onClick={handlePlay}
                            disabled={isPlaying}
                            className="bg-green-500 text-white px-3 py-1 rounded"
                        >▶</button>
                        <button
                            onClick={handlePause}
                            disabled={!isPlaying}
                            className="bg-yellow-500 text-white px-3 py-1 rounded"
                        >⏸</button>
                        <button
                            onClick={handleStop}
                            className="bg-red-500 text-white px-3 py-1 rounded"
                        >⏹</button>

                        <input
                            type="range"
                            min={0}
                            max={duration || 0}
                            step="0.1"
                            value={currentTime}
                            onChange={handleSeek}
                            className="flex-1"
                        />

                        <span className="text-sm text-gray-600">
                            {Math.floor(currentTime)} / {Math.floor(duration)}s
                        </span>
                    </div>
                </>
            )}
        </div>
    );
}

