# # #C:\Users\nqt00\Desktop\ITAI\modelTTS\inference.py
# #
# # import torch
# # import json
# # import numpy as np
# # import re, regex, unicodedata
# # from types import SimpleNamespace
# # from modelTTS.models import DurationNet, SynthesizerTrn
# #
# # # ===== Cấu hình =====
# # config_file = "config.json"
# # duration_model_path = "duration_model.pth"
# # tts_model_path = "gen_630k.pth"
# # phone_set_file = "phone_set.json"
# # device = "cuda" if torch.cuda.is_available() else "cpu"
# #
# # # ===== Load config và bảng phoneme =====
# # with open(config_file, "r", encoding="utf-8") as f:
# #     hps = json.load(f, object_hook=lambda x: SimpleNamespace(**x))
# # with open(phone_set_file, "r", encoding="utf-8") as f:
# #     phone_set = json.load(f)
# #
# # sil_idx = phone_set.index("sil")
# #
# # # ===== Các hàm xử lý văn bản =====
# # def text_to_phone_idx(text):
# #     text = unicodedata.normalize("NFKC", text.lower())
# #     text = re.sub(r"\s+", " ", text).strip()
# #     tokens = []
# #     for c in text:
# #         if c in ":,.!?;(":
# #             tokens.append(sil_idx)
# #         elif c in phone_set:
# #             tokens.append(phone_set.index(c))
# #         elif c == " ":
# #             tokens.append(0)
# #     if tokens[0] != sil_idx:
# #         tokens = [sil_idx, 0] + tokens
# #     if tokens[-1] != sil_idx:
# #         tokens = tokens + [0, sil_idx]
# #     return tokens
# #
# # # ===== Load mô hình =====
# # def load_models():
# #     duration_net = DurationNet(hps.data.vocab_size, 64, 4).to(device)
# #     duration_net.load_state_dict(torch.load(duration_model_path, map_location=device))
# #     duration_net.eval()
# #
# #     generator = SynthesizerTrn(
# #         hps.data.vocab_size,
# #         hps.data.filter_length // 2 + 1,
# #         hps.train.segment_size // hps.data.hop_length,
# #         **vars(hps.model),
# #     ).to(device)
# #     del generator.enc_q
# #
# #     ckpt = torch.load(tts_model_path, map_location=device)
# #     params = {k[7:] if k.startswith("module.") else k: v for k, v in ckpt["net_g"].items()}
# #     generator.load_state_dict(params, strict=False)
# #     generator.eval()
# #     return duration_net, generator
# #
# # # ===== TTS chính =====
# # def speak(text):
# #     duration_net, generator = load_models()
# #     phone_idx = text_to_phone_idx(text)
# #     phone_idx = torch.LongTensor([phone_idx]).to(device)
# #     phone_length = torch.LongTensor([phone_idx.shape[1]]).to(device)
# #
# #     with torch.inference_mode():
# #         phone_duration = duration_net(phone_idx, phone_length)[:, :, 0] * 1000
# #         phone_duration = torch.where(
# #             phone_idx == sil_idx, torch.clamp_min(phone_duration, 200), phone_duration
# #         )
# #         phone_duration = torch.where(phone_idx == 0, 0, phone_duration)
# #         end_time = torch.cumsum(phone_duration, dim=-1)
# #         start_time = end_time - phone_duration
# #         start_frame = start_time / 1000 * hps.data.sampling_rate / hps.data.hop_length
# #         end_frame = end_time / 1000 * hps.data.sampling_rate / hps.data.hop_length
# #         spec_length = end_frame.max(dim=-1).values
# #         pos = torch.arange(0, spec_length.item(), device=device)
# #         attn = torch.logical_and(
# #             pos[None, :, None] >= start_frame[:, None, :],
# #             pos[None, :, None] < end_frame[:, None, :],
# #         ).float()
# #         y_hat = generator.infer(
# #             phone_idx, phone_length, spec_length, attn, max_len=None, noise_scale=0.0
# #         )[0]
# #     wave = y_hat[0, 0].data.cpu().numpy()
# #     return hps.data.sampling_rate, (wave * (2**15)).astype(np.int16)
# # C:\Users\nqt00\Desktop\ITAI\modelTTS\inference.py
#
# import os
# import torch
# import json
# import numpy as np
# import re
# import regex
# import unicodedata
# from types import SimpleNamespace
# from .models import DurationNet, SynthesizerTrn  # Import tương đối
#
# # ===== Thư mục base của module =====
# BASE_DIR = os.path.dirname(__file__)
#
# # ===== Cấu hình =====
# config_file = os.path.join(BASE_DIR, "config.json")
# duration_model_path = os.path.join(BASE_DIR, "duration_model.pth")
# tts_model_path = os.path.join(BASE_DIR, "gen_630k.pth")
# phone_set_file = os.path.join(BASE_DIR, "phone_set.json")
# device = "cuda" if torch.cuda.is_available() else "cpu"
#
# # ===== Load config và bảng phoneme =====
# with open(config_file, "r", encoding="utf-8") as f:
#     hps = json.load(f, object_hook=lambda x: SimpleNamespace(**x))
#
# with open(phone_set_file, "r", encoding="utf-8") as f:
#     phone_set = json.load(f)
#
# sil_idx = phone_set.index("sil")
#
# # ===== Các hàm xử lý văn bản =====
# def text_to_phone_idx(text):
#     text = unicodedata.normalize("NFKC", text.lower())
#     text = re.sub(r"\s+", " ", text).strip()
#     tokens = []
#     for c in text:
#         if c in ":,.!?;(":
#             tokens.append(sil_idx)
#         elif c in phone_set:
#             tokens.append(phone_set.index(c))
#         elif c == " ":
#             tokens.append(0)
#     if tokens[0] != sil_idx:
#         tokens = [sil_idx, 0] + tokens
#     if tokens[-1] != sil_idx:
#         tokens = tokens + [0, sil_idx]
#     return tokens
#
# # ===== Load mô hình =====
# def load_models():
#     duration_net = DurationNet(hps.data.vocab_size, 64, 4).to(device)
#     duration_net.load_state_dict(torch.load(duration_model_path, map_location=device))
#     duration_net.eval()
#
#     generator = SynthesizerTrn(
#         hps.data.vocab_size,
#         hps.data.filter_length // 2 + 1,
#         hps.train.segment_size // hps.data.hop_length,
#         **vars(hps.model),
#     ).to(device)
#     del generator.enc_q
#
#     ckpt = torch.load(tts_model_path, map_location=device)
#     params = {k[7:] if k.startswith("module.") else k: v for k, v in ckpt["net_g"].items()}
#     generator.load_state_dict(params, strict=False)
#     generator.eval()
#     return duration_net, generator
#
# # ===== TTS chính =====
# def speak(text):
#     duration_net, generator = load_models()
#     phone_idx = text_to_phone_idx(text)
#     phone_idx = torch.LongTensor([phone_idx]).to(device)
#     phone_length = torch.LongTensor([phone_idx.shape[1]]).to(device)
#
#     with torch.inference_mode():
#         phone_duration = duration_net(phone_idx, phone_length)[:, :, 0] * 1000
#         phone_duration = torch.where(
#             phone_idx == sil_idx, torch.clamp_min(phone_duration, 200), phone_duration
#         )
#         phone_duration = torch.where(phone_idx == 0, 0, phone_duration)
#         end_time = torch.cumsum(phone_duration, dim=-1)
#         start_time = end_time - phone_duration
#         start_frame = start_time / 1000 * hps.data.sampling_rate / hps.data.hop_length
#         end_frame = end_time / 1000 * hps.data.sampling_rate / hps.data.hop_length
#         spec_length = end_frame.max(dim=-1).values
#         pos = torch.arange(0, spec_length.item(), device=device)
#         attn = torch.logical_and(
#             pos[None, :, None] >= start_frame[:, None, :],
#             pos[None, :, None] < end_frame[:, None, :],
#         ).float()
#         y_hat = generator.infer(
#             phone_idx, phone_length, spec_length, attn, max_len=None, noise_scale=0.0
#         )[0]
#
#     wave = y_hat[0, 0].data.cpu().numpy()
#     return hps.data.sampling_rate, (wave * (2**15)).astype(np.int16)
import os
import torch
import json
import numpy as np
import re
import unicodedata
from types import SimpleNamespace
from .models import DurationNet, SynthesizerTrn  # Import tương đối

# ===== Thư mục base của module =====
BASE_DIR = os.path.dirname(__file__)

# ===== Cấu hình =====
config_file = os.path.join(BASE_DIR, "config.json")
duration_model_path = os.path.join(BASE_DIR, "duration_model.pth")
tts_model_path = os.path.join(BASE_DIR, "gen_630k.pth")
phone_set_file = os.path.join(BASE_DIR, "phone_set.json")
device = "cuda" if torch.cuda.is_available() else "cpu"

# ===== Load config và bảng phoneme =====
with open(config_file, "r", encoding="utf-8") as f:
    hps = json.load(f, object_hook=lambda x: SimpleNamespace(**x))

with open(phone_set_file, "r", encoding="utf-8") as f:
    phone_set = json.load(f)

sil_idx = phone_set.index("sil")

# ===== Dictionary đọc số =====
digits = ["không", "một", "hai", "ba", "bốn", "năm", "sáu", "bảy", "tám", "chín"]

def read_number(num: str) -> str:
    if len(num) == 1:
        return digits[int(num)]
    elif len(num) == 2 and num.isdigit():
        n = int(num)
        end = digits[n % 10]
        if n == 10:
            return "mười"
        if n % 10 == 5:
            end = "lăm"
        if n % 10 == 0:
            return digits[n // 10] + " mươi"
        elif n < 20:
            return "mười " + end
        else:
            if n % 10 == 1:
                end = "mốt"
            return digits[n // 10] + " mươi " + end
    elif len(num) == 3 and num.isdigit():
        n = int(num)
        if n % 100 == 0:
            return digits[n // 100] + " trăm"
        elif num[1] == "0":
            return digits[n // 100] + " trăm lẻ " + digits[n % 100]
        else:
            return digits[n // 100] + " trăm " + read_number(num[1:])
    elif len(num) >= 4 and len(num) <= 6 and num.isdigit():
        n = int(num)
        n1 = n // 1000
        return read_number(str(n1)) + " ngàn " + read_number(num[-3:])
    elif "," in num:
        n1, n2 = num.split(",")
        return read_number(n1) + " phẩy " + read_number(n2)
    elif "." in num:
        parts = num.split(".")
        if len(parts) == 2:
            if parts[1] == "000":
                return read_number(parts[0]) + " ngàn"
            elif parts[1].startswith("00"):
                end = digits[int(parts[1][2:])]
                return read_number(parts[0]) + " ngàn lẻ " + end
            else:
                return read_number(parts[0]) + " ngàn " + read_number(parts[1])
        elif len(parts) == 3:
            return (
                read_number(parts[0])
                + " triệu "
                + read_number(parts[1])
                + " ngàn "
                + read_number(parts[2])
            )
    return num

# ===== Hàm chuyển văn bản sang phoneme index =====
def text_to_phone_idx(text):
    text = unicodedata.normalize("NFKC", text.lower())
    text = re.sub(r"\s+", " ", text).strip()

    # Chuyển số thành chữ
    def replace_number(match):
        return read_number(match.group())

    text = re.sub(r"\d+([,.]\d+)?", replace_number, text)

    tokens = []
    for c in text:
        if c in ":,.!?;(":
            tokens.append(sil_idx)
        elif c in phone_set:
            tokens.append(phone_set.index(c))
        elif c == " ":
            tokens.append(0)

    if tokens and tokens[0] != sil_idx:
        tokens = [sil_idx, 0] + tokens
    if tokens and tokens[-1] != sil_idx:
        tokens = tokens + [0, sil_idx]

    return tokens

# ===== Load mô hình =====
def load_models():
    duration_net = DurationNet(hps.data.vocab_size, 64, 4).to(device)
    duration_net.load_state_dict(torch.load(duration_model_path, map_location=device))
    duration_net.eval()

    generator = SynthesizerTrn(
        hps.data.vocab_size,
        hps.data.filter_length // 2 + 1,
        hps.train.segment_size // hps.data.hop_length,
        **vars(hps.model),
    ).to(device)
    del generator.enc_q

    ckpt = torch.load(tts_model_path, map_location=device)
    params = {k[7:] if k.startswith("module.") else k: v for k, v in ckpt["net_g"].items()}
    generator.load_state_dict(params, strict=False)
    generator.eval()
    return duration_net, generator

# ===== TTS chính =====
def speak(text):
    duration_net, generator = load_models()
    phone_idx = text_to_phone_idx(text)
    phone_idx = torch.LongTensor([phone_idx]).to(device)
    phone_length = torch.LongTensor([phone_idx.shape[1]]).to(device)

    with torch.inference_mode():
        phone_duration = duration_net(phone_idx, phone_length)[:, :, 0] * 1000
        phone_duration = torch.where(
            phone_idx == sil_idx, torch.clamp_min(phone_duration, 200), phone_duration
        )
        phone_duration = torch.where(phone_idx == 0, 0, phone_duration)
        end_time = torch.cumsum(phone_duration, dim=-1)
        start_time = end_time - phone_duration
        start_frame = start_time / 1000 * hps.data.sampling_rate / hps.data.hop_length
        end_frame = end_time / 1000 * hps.data.sampling_rate / hps.data.hop_length
        spec_length = end_frame.max(dim=-1).values
        pos = torch.arange(0, spec_length.item(), device=device)
        attn = torch.logical_and(
            pos[None, :, None] >= start_frame[:, None, :],
            pos[None, :, None] < end_frame[:, None, :],
        ).float()
        y_hat = generator.infer(
            phone_idx, phone_length, spec_length, attn, max_len=None, noise_scale=0.0
        )[0]

    wave = y_hat[0, 0].data.cpu().numpy()
    return hps.data.sampling_rate, (wave * (2**15)).astype(np.int16)
