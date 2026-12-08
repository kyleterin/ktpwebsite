// Single source of truth for the card — swap these values with real details.
export const CARD = {
  name: "Kyle-Terin Phillip",
  line1: "KYLE-TERIN",
  line2: "PHILLIP",
  role: "Production Coordinator & High-Profile Client Assistant",
  overline: "Events — High-Profile Clients — Brand & Creative",
  tagline: "Trusted backstage by multi-platinum headliners and Fortune 500 leadership.",
  location: "Las Vegas / Los Angeles",
  travel: "Global travel ready",
  availability: "Booking 2027",
  email: "kyle.terin@gmail.com",
  phoneDisplay: "702-683-7082",
  phoneRaw: "+17026837082",
  whatsapp: "https://wa.me/17026837082?text=Hi%20Kyle-Terin%2C%20reaching%20out%20about%20a%20production",
  instagram: "https://instagram.com/kyleterin",
  instagramHandle: "@kyleterin",
  linkedin: "https://www.linkedin.com/in/kyle-terin-phillip-43b613117/",
  linkedinHandle: "in/kyle-terin-phillip",
  booking: "https://calendar.google.com/calendar/render?action=TEMPLATE&text=Intro%20Call%20%E2%80%94%20Kyle-Terin%20Phillip&details=15-minute%20intro%20call%20to%20scope%20your%20project.&add=kyle.terin@gmail.com",
  bookingHandle: "Google Calendar invite",
  note: "High-profile client support & artist relations, live events & experiential, brand partnerships — Las Vegas based, travel ready.",
  vcfFilename: "kyle-terin-phillip.vcf",
};

// Photos live in /public/photos so they can't disappear with an outside host.
// `position` is the CSS object-position that keeps Kyle-Terin in frame when cropped.
// Hero photos are pre-cropped so the face sits at 75% / 32%, right of the headline.
export interface Photo {
  src: string;
  alt: string;
  position: string;
}

export const IMAGES: { hero: Photo[]; portrait: Photo[] } = {
  hero: [
    { src: "/photos/hero-1.webp", alt: "Kyle-Terin Phillip backstage", position: "75% 32%" },
    { src: "/photos/hero-2.webp", alt: "Kyle-Terin Phillip running The Female Quotient brunch at AWS re:Invent", position: "75% 32%" },
    { src: "/photos/hero-3.webp", alt: "Kyle-Terin Phillip on stage at a club show", position: "75% 32%" },
  ],
  portrait: [
    { src: "/photos/portrait-1.webp", alt: "Portrait of Kyle-Terin Phillip", position: "42% 30%" },
    { src: "/photos/portrait-2.webp", alt: "Kyle-Terin Phillip", position: "50% 25%" },
  ],
};

export const MARQUEE_ITEMS = [
  "ALLEGIANT STADIUM",
  "EDC — INSOMNIAC",
  "ORACLE AI WORLD",
  "COWBOY CARTER TOUR",
  "PITBULL RESIDENCY",
  "NKOTB RESIDENCY",
  "T-MOBILE ARENA",
  "HARD SUMMER",
  "COPA AMÉRICA",
  "SOFI STADIUM",
  "SAMSUNG CES",
  "THE FEMALE QUOTIENT × AWS RE:INVENT",
  "SYBERJET × NBAA-BACE",
  "LATIN GRAMMYS",
];

// The three things Kyle-Terin sells. Credits name events, not the people assisted,
// so the client-support pillar stays discreet.
export interface Pillar {
  key: string;
  title: string;
  line: string;
  credits: string[];
}

export const PILLARS: Pillar[] = [
  {
    key: "client-support",
    title: "High-Profile Clients & Artist Relations",
    line: "Artist relations and discreet, ahead-of-the-ask support for multi-platinum headliners, a billionaire tech founder and Fortune 500 C-suite, and FIFA leadership: travel, schedules, transport and everything backstage.",
    credits: ["Vegas residencies — artist support", "Oracle AI World — founder & C-suite", "Samsung CES — VIP PA", "Copa América — FIFA/CONMEBOL transport"],
  },
  {
    key: "events",
    title: "Events & Experiential",
    line: "Production coordination from load-in to last call, across stadiums, residencies, festivals and keynotes.",
    credits: ["Kendrick Lamar — The Pop Out", "Cowboy Carter Tour", "Latin Grammys", "EDC", "iHeartRadio Music Festival"],
  },
  {
    key: "brand",
    title: "Brand, Culture & Creative",
    line: "Brand partnerships and culture-led activations, with the creative eye to make them look right.",
    credits: ["SyberJet SJ36 unveiling — NBAA-BACE", "Dove Men × NicVans at LIV Beach", "Jack's Garage × McLaren — F1 Las Vegas", "The Female Quotient at AWS re:Invent"],
  },
];

export const PRODUCTION_TYPES = [
  "Live Tour / Festival",
  "Corporate Keynote",
  "Experiential / Brand",
  "High-Profile Client Support",
  "Artist Relations",
  "Creative / Design",
  "Something Else",
];
