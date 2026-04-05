package com.rag.rag_backend.entity;
import com.fasterxml.jackson.annotation.JsonIgnore;
import jakarta.persistence.*;
import lombok.*;

@Entity
@Data
@NoArgsConstructor
@AllArgsConstructor
@Builder
public class PipelineResult {

    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;

    private String pipelineName;

    private Integer chunkSize;

    private String embeddingModel;

    private String searchType;

    private Double latency;

    private Double score;

    private Integer contextLength;

    @Column(length = 2000)
    private String metrics;

    @ManyToOne
    @JoinColumn(name = "experiment_id")
    @JsonIgnore
    private Experiment experiment;
}