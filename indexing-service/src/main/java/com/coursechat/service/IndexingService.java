package com.coursechat.service;

import com.coursechat.model.Chunk;
import org.springframework.stereotype.Service;

import java.util.*;
import java.util.concurrent.ConcurrentHashMap;

@Service
public class IndexingService {

    private static final int CHUNK_SIZE = 200;
    private static final int OVERLAP = 20;

    private final Map<String, List<Chunk>> store = new ConcurrentHashMap<>();

    public List<String> chunkAndStore(String courseCode, String text) {
        String[] words = text.trim().split("\\s+");
        List<Chunk> chunks = new ArrayList<>();
        int step = CHUNK_SIZE - OVERLAP;
        for (int i = 0; i < words.length; i += step) {
            int end = Math.min(i + CHUNK_SIZE, words.length);
            String chunkText = String.join(" ", Arrays.copyOfRange(words, i, end));
            chunks.add(new Chunk(courseCode, chunks.size(), chunkText));
            if (end == words.length) break;
        }
        store.put(courseCode, chunks);
        return chunks.stream().map(Chunk::text).toList();
    }

    public List<Chunk> getChunks(String courseCode) {
        return store.getOrDefault(courseCode, List.of());
    }

    public Set<String> indexedCourses() {
        return store.keySet();
    }
}
