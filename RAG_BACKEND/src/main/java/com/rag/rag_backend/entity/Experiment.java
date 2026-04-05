package com.rag.rag_backend.entity;


import jakarta.persistence.*;
import lombok.*;

import java.time.LocalDateTime;
import java.util.List;

@Entity
@Data
@NoArgsConstructor
@AllArgsConstructor
@Builder
public class Experiment {

    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;

    private String question;

    private String bestPipeline;

    @Column(name="created_at")
    private LocalDateTime createdAt = LocalDateTime.now();

    @OneToMany(mappedBy = "experiment", cascade = CascadeType.ALL)
    private List<PipelineResult> pipelineResults;

    @Column(length = 2000)
    private String reason;

    @Column(length = 2000)
    private String bestMetrics;
}