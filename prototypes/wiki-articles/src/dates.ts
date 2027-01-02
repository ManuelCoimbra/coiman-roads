/** The first and last possible day of a date, or undefined when the text is not a valid date. */
export function range(date: string): [string, string] | undefined {
  if (date === "?") return ["0000-01-01", "9999-12-31"];
  if (date === "..") return ["9999-12-31", "9999-12-31"];
  if (date.startsWith("~")) return range(date.slice(1));
  if (date.includes("/")) {
    const [a, b, ...rest] = date.split("/").map(range);
    return a && b && !rest.length && a[0] <= b[1] ? [a[0], b[1]] : undefined;
  }
  const match = /^(\d{4})(?:-(\d{2})(?:-(\d{2}))?)?$/.exec(date);
  if (!match) return undefined;
  const [, year, month, day] = match;
  if (!month) return [`${year}-01-01`, `${year}-12-31`];
  const last = new Date(Date.UTC(Number(year), Number(month), 0)).getUTCDate();
  if (Number(month) < 1 || Number(month) > 12) return undefined;
  if (!day) return [`${year}-${month}-01`, `${year}-${month}-${last}`];
  return Number(day) >= 1 && Number(day) <= last ? [date, date] : undefined;
}

export function addMonths(day: string, months: number): string {
  const [y, m, d] = day.split("-").map(Number) as [number, number, number];
  const last = new Date(Date.UTC(y, m - 1 + months + 1, 0)).getUTCDate();
  return new Date(Date.UTC(y, m - 1 + months, Math.min(d, last))).toISOString().slice(0, 10);
}

const MONTHS = ["janeiro", "fevereiro", "março", "abril", "maio", "junho", "julho", "agosto", "setembro", "outubro", "novembro", "dezembro"];
export function showDate(date: string): string {
  if (date === "?") return "data desconhecida";
  if (date === "..") return "hoje";
  if (date.startsWith("~")) return `cerca de ${showDate(date.slice(1))}`;
  if (date.includes("/")) return `entre ${date.split("/").map(showDate).join(" e ")}`;
  const [y, m, d] = date.split("-");
  const month = m ? MONTHS[Number(m) - 1] : undefined;
  return d ? `${Number(d)} de ${month} de ${y}` : month ? `${month} de ${y}` : y!;
}
