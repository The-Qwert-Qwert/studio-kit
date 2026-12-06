import { VIDEO } from "./theme";

export function secToFrames(seconds: number, fps: number = VIDEO.fps): number {
  return Math.round(seconds * fps);
}

export function framesToSec(frames: number, fps: number = VIDEO.fps): number {
  return Number((frames / fps).toFixed(3));
}

export function timecodeToSec(timecode: string): number {
  const parts = timecode.trim().split(":");
  if (parts.length === 1) return Number(parts[0]);
  if (parts.length === 2) return Number(parts[0]) * 60 + Number(parts[1]);
  throw new Error(`Invalid timecode: "${timecode}"`);
}

export function shotWindow(
  inSec: number,
  durSec: number,
  fps: number = VIDEO.fps,
): { from: number; durationInFrames: number } {
  const from = secToFrames(inSec, fps);
  const end = secToFrames(inSec + durSec, fps);
  return { from, durationInFrames: Math.max(1, end - from) };
}

export function subtitleWindow(
  subInSec: number,
  subOutSec: number,
  shotInSec: number,
  fps: number = VIDEO.fps,
): { startFrame: number; endFrame: number } {
  const startFrame = Math.max(0, secToFrames(subInSec - shotInSec, fps));
  const endFrame = Math.max(startFrame + 1, secToFrames(subOutSec - shotInSec, fps));
  return { startFrame, endFrame };
}