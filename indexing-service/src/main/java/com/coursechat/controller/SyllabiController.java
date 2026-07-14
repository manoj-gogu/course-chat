package com.coursechat.controller;

import com.coursechat.service.IndexingService;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;

import java.util.List;
import java.util.Map;

@RestController
@RequestMapping("/syllabi")
public class SyllabiController {

    private final IndexingService indexingService;

    public SyllabiController(IndexingService indexingService) {
        this.indexingService = indexingService;
    }

    @PostMapping("/chunk")
    public ResponseEntity<?> chunk(@RequestBody Map<String, String> body) {
        String courseCode = body.get("course_code");
        String text = body.get("text");
        if (courseCode == null || text == null)
            return ResponseEntity.badRequest().body(Map.of("error", "course_code and text are required"));
        List<String> chunks = indexingService.chunkAndStore(courseCode, text);
        return ResponseEntity.ok(Map.of(
            "course_code", courseCode,
            "chunks", chunks,
            "count", chunks.size()
        ));
    }

    @GetMapping("/{courseCode}/chunks")
    public ResponseEntity<?> getChunks(@PathVariable String courseCode) {
        var chunks = indexingService.getChunks(courseCode);
        if (chunks.isEmpty())
            return ResponseEntity.notFound().build();
        return ResponseEntity.ok(chunks);
    }

    @GetMapping("/health")
    public ResponseEntity<?> health() {
        return ResponseEntity.ok(Map.of("status", "ok", "indexed", indexingService.indexedCourses()));
    }
}
