const longDate = new Intl.DateTimeFormat("en-GB", { dateStyle: "long", timeZone: "UTC" });

export const formatDate = (date: string): string => longDate.format(new Date(`${date}T00:00:00Z`));
