"""
Sprint 6 — Task 2: GPU/NPU Acceleration Config
Tiered Performance Settings for low / mid / high-end devices.

Usage:
    from mobile_config import MobileConfig, DeviceProfiler

    # Auto-detect device tier
    profiler = DeviceProfiler()
    tier = profiler.detect_tier()
    config = MobileConfig.for_tier(tier)
    print(config)
"""

import time
import platform
import json
from dataclasses import dataclass, asdict
from typing import Optional


# ─────────────────────────── Performance Tiers ───────────────────────────────

@dataclass
class PerformanceConfig:
    """Performance configuration for a specific device tier."""

    tier: str                    # 'low', 'mid', 'high'
    input_size: int              # image crop size (px)
    inference_interval_ms: int   # how often to run inference
    use_gpu: bool                # enable GPU delegate
    use_nnapi: bool              # enable Android NNAPI (NPU)
    use_metal: bool              # enable iOS Metal GPU
    num_threads: int             # CPU thread count
    quantized: bool              # use INT8 quantized model
    max_batch_size: int          # batch size for inference
    frame_skip: int              # skip N frames between predictions
    target_latency_ms: int       # target latency goal
    description: str             # human-readable description

    def to_dict(self):
        return asdict(self)

    def __str__(self):
        return (
            f"[{self.tier.upper()} TIER]\n"
            f"  Input size      : {self.input_size}x{self.input_size}px\n"
            f"  Inference every : {self.inference_interval_ms}ms\n"
            f"  GPU enabled     : {self.use_gpu}\n"
            f"  NNAPI (NPU)     : {self.use_nnapi}\n"
            f"  Threads         : {self.num_threads}\n"
            f"  Quantized INT8  : {self.quantized}\n"
            f"  Target latency  : {self.target_latency_ms}ms\n"
            f"  Frame skip      : every {self.frame_skip + 1} frames\n"
            f"  Description     : {self.description}"
        )


class MobileConfig:
    """Factory for device-tier performance configurations."""

    # ── Low-end device (e.g. budget Android, older phones) ───────────────────
    LOW = PerformanceConfig(
        tier="low",
        input_size=64,
        inference_interval_ms=500,
        use_gpu=False,
        use_nnapi=False,
        use_metal=False,
        num_threads=2,
        quantized=True,
        max_batch_size=1,
        frame_skip=2,
        target_latency_ms=150,
        description="Budget device — INT8 quantized, small crops, low frequency",
    )

    # ── Mid-range device (e.g. standard Android, iPhone SE) ──────────────────
    MID = PerformanceConfig(
        tier="mid",
        input_size=96,
        inference_interval_ms=200,
        use_gpu=True,
        use_nnapi=True,
        use_metal=False,
        num_threads=4,
        quantized=True,
        max_batch_size=1,
        frame_skip=1,
        target_latency_ms=80,
        description="Mid-range device — GPU + NNAPI, standard crops",
    )

    # ── High-end device (e.g. flagship Android, iPhone 14+) ──────────────────
    HIGH = PerformanceConfig(
        tier="high",
        input_size=96,
        inference_interval_ms=50,
        use_gpu=True,
        use_nnapi=True,
        use_metal=True,
        num_threads=8,
        quantized=False,
        max_batch_size=4,
        frame_skip=0,
        target_latency_ms=50,
        description="Flagship device — full precision, GPU/NPU, every frame",
    )

    # ── Web / Desktop fallback ────────────────────────────────────────────────
    WEB = PerformanceConfig(
        tier="web",
        input_size=96,
        inference_interval_ms=100,
        use_gpu=False,
        use_nnapi=False,
        use_metal=False,
        num_threads=4,
        quantized=False,
        max_batch_size=1,
        frame_skip=0,
        target_latency_ms=100,
        description="Web/desktop deployment — CPU inference, no mobile delegates",
    )

    TIERS = {"low": LOW, "mid": MID, "high": HIGH, "web": WEB}

    @classmethod
    def for_tier(cls, tier: str) -> PerformanceConfig:
        """Get config for a specific tier name."""
        return cls.TIERS.get(tier.lower(), cls.WEB)

    @classmethod
    def all_tiers(cls):
        """Return all tier configs."""
        return cls.TIERS

    @classmethod
    def save(cls, config: PerformanceConfig, path: str):
        """Save config to JSON file."""
        with open(path, 'w') as f:
            json.dump(config.to_dict(), f, indent=2)
        print(f"Config saved to: {path}")

    @classmethod
    def load(cls, path: str) -> dict:
        """Load config from JSON file."""
        with open(path) as f:
            return json.load(f)


# ─────────────────────────── Device Profiler ─────────────────────────────────

class DeviceProfiler:
    """
    Auto-detects device capabilities and recommends a performance tier.
    Works on CPU — no GPU access needed for profiling.
    """

    def __init__(self):
        self.platform = platform.system()    # Windows / Linux / Darwin
        self.cpu_count = None
        self.ram_gb = None
        self.has_cuda = False
        self._profile()

    def _profile(self):
        """Gather device specs."""
        import os
        self.cpu_count = os.cpu_count() or 2

        try:
            import psutil
            self.ram_gb = psutil.virtual_memory().total / (1024 ** 3)
        except ImportError:
            self.ram_gb = None

        try:
            import torch
            self.has_cuda = torch.cuda.is_available()
        except ImportError:
            self.has_cuda = False

    def run_cpu_benchmark(self, duration_s=1.0):
        """Simple CPU benchmark — count floating-point ops per second."""
        import numpy as np
        count = 0
        t0 = time.time()
        while time.time() - t0 < duration_s:
            _ = np.dot(np.random.rand(64, 64), np.random.rand(64, 64))
            count += 1
        return count  # ops/sec

    def detect_tier(self) -> str:
        """
        Auto-detect device tier based on CPU count, RAM, and benchmark score.

        Returns: 'low', 'mid', 'high', or 'web'
        """
        print("Profiling device...")

        score = self.run_cpu_benchmark(duration_s=0.5)
        print(f"  Platform   : {self.platform}")
        print(f"  CPU cores  : {self.cpu_count}")
        print(f"  RAM        : {f'{self.ram_gb:.1f} GB' if self.ram_gb else 'unknown'}")
        print(f"  CUDA GPU   : {self.has_cuda}")
        print(f"  CPU score  : {score} ops/s")

        # Scoring rules
        if self.has_cuda or (self.cpu_count and self.cpu_count >= 8 and score > 300):
            tier = "high"
        elif self.cpu_count and self.cpu_count >= 4 and score > 150:
            tier = "mid"
        else:
            tier = "low"

        # Web/desktop override — if running on desktop OS treat as web
        if self.platform in ("Windows", "Darwin", "Linux") and not self.has_cuda:
            tier = "web"

        print(f"  Recommended tier: {tier.upper()}")
        return tier

    def full_report(self) -> dict:
        """Return a full profiling report as a dict."""
        score = self.run_cpu_benchmark(duration_s=0.5)
        tier  = self.detect_tier()
        config = MobileConfig.for_tier(tier)

        return {
            "platform":   self.platform,
            "cpu_cores":  self.cpu_count,
            "ram_gb":     round(self.ram_gb, 1) if self.ram_gb else None,
            "has_cuda":   self.has_cuda,
            "cpu_score":  score,
            "tier":       tier,
            "config":     config.to_dict(),
        }


# ─────────────────────────── Quick test ──────────────────────────────────────

if __name__ == "__main__":
    print("=" * 50)
    print("Sprint 6 — Mobile Config & Device Profiler")
    print("=" * 50)

    print("\n--- All Tier Configs ---")
    for name, cfg in MobileConfig.all_tiers().items():
        print(f"\n{cfg}\n")

    print("\n--- Auto Device Detection ---")
    profiler = DeviceProfiler()
    tier     = profiler.detect_tier()
    config   = MobileConfig.for_tier(tier)

    print(f"\nSelected config for this device:\n{config}")

    # Save config to file
    MobileConfig.save(config, 'tflite_models/device_config.json')