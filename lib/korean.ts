type ParticlePair = "을/를" | "이/가" | "은/는" | "과/와" | "으로/로";

export function koreanParticle(text: string, pair: ParticlePair): string {
  const [withBatchim, withoutBatchim] = pair.split("/");
  const ending = text.normalize("NFC").trim().replace(/[\s.,!?…'"’”‘“()[\]{}]+$/u, "").slice(-1);
  let batchim: number | undefined;

  if (/^[가-힣]$/u.test(ending)) {
    batchim = (ending.charCodeAt(0) - 0xac00) % 28;
  } else if (/^[0-9]$/.test(ending)) {
    // Final consonants of 영, 일, 이, 삼, 사, 오, 육, 칠, 팔, 구.
    batchim = [21, 8, 0, 16, 0, 0, 1, 8, 8, 0][Number(ending)];
  }

  if (batchim === undefined) return `${withBatchim}(${withoutBatchim})`;
  if (pair === "으로/로" && batchim === 8) return withoutBatchim;
  return batchim ? withBatchim : withoutBatchim;
}
