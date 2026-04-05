package com.rag.rag_backend.dto;



import lombok.Data;



@Data
public class PipelineResultRequest {

    private String pipeline;

    private Integer chunk_size;

    private Double latency_seconds;

    private Double score;

    private String embedding_model;

    private String search_type;

    private String metrics;
}