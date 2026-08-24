import { z, defineCollection } from 'astro:content';
import { glob } from 'astro/loaders';

const guides = defineCollection({
  loader: glob({ pattern: "*.md", base: "./src/content/guides" }),
  schema: z.object({
    title: z.string(),
    description: z.string(),
    pubDate: z.coerce.date(),
    updatedDate: z.coerce.date().optional(),
    heroImage: z.string().optional(),
    imageAlt: z.string().optional(),
    author: z.string().default('IPTV Nordic Technical Team'),
    tags: z.array(z.string()).default([]),
  }),
});

export const collections = { guides };
